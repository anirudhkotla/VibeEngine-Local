from langchain_ollama import ChatOllama

coding_llm = ChatOllama(model="codellama", temperature=0)

def coder_node(state):
    target = state["current_file"]
    feedback = state.get("feedback", "")
    print(f"[Coder] Writing {target}..." + (f" (Applying feedback)" if feedback else ""))
    
    prompt = f"""
    SRS: {state['srs']}
    File to write: {target}
    Previous feedback: {feedback}
    
    Output ONLY the raw Python code. Do not use markdown backticks (```).
    """
    
    response = coding_llm.invoke(prompt).content
    # Aggressive cleaning of markdown
    clean_code = response.replace("```python", "").replace("```", "").strip()
    
    state["workspace"].files[target] = clean_code
    return {"workspace": state["workspace"]}