import re
from langchain_ollama import ChatOllama
from state import FileSystem

llm = ChatOllama(model="llama3.1", temperature=0)

def designer_node(state):
    print("\n[Designer] Designing System Architecture...")
    instructions = f"""
    Act as a Lead Architect. For: '{state['prompt']}'
    1. List ONLY filenames.
    2. List ONLY necessary pip libraries.
    3. Write a brief SRS.
    
    Format EXACTLY:
    FILES: main.py, utils.py
    LIBS: flask, requests
    SRS: requirements here
    """
    response = llm.invoke(instructions).content
    
    # Robust Parsing
    try:
        files_part = response.split("FILES:")[1].split("LIBS:")[0].strip()
        libs_part = response.split("LIBS:")[1].split("SRS:")[0].strip()
        srs_content = response.split("SRS:")[1].strip()
        
        file_list = re.findall(r'[\w\./-]+\.[\w]+', files_part)
        lib_list = [l.strip() for l in libs_part.split(",") if l.strip()]
    except:
        file_list, lib_list, srs_content = ["main.py"], [], response

    return {"plan": file_list, "dependencies": lib_list, "srs": srs_content, "workspace": FileSystem()}