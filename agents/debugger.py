from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3.1", temperature=0)

def debugger_node(state):
    target = state["current_file"]
    code = state["workspace"].files[target]
    print(f"[Debugger] Reviewing {target} (Attempt {state['retry_count'] + 1}/2)...")
    
    prompt = f"Review this code for errors:\n\n{code}\n\nRespond with 'CLEAN' if no errors, otherwise list bugs."
    response = llm.invoke(prompt).content

    if "CLEAN" in response.upper() or state["retry_count"] >= 1:
        return {"feedback": "", "retry_count": 0}
    
    print(f"[Debugger] Found issues in {target}")
    return {"feedback": response, "retry_count": state["retry_count"] + 1}