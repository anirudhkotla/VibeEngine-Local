import re

def maintainer_node(state):
    print("[Maintainer] Evaluating progress...")
    plan = state["plan"]
    workspace_files = state["workspace"].files.keys()
    
    for file_path in plan:
        # Clean the filename again just in case
        clean_name = re.search(r'[\w\./-]+\.[\w]+', file_path)
        if clean_name:
            target = clean_name.group(0)
            if target not in workspace_files:
                print(f"[Maintainer] Assigning: {target}")
                return {"current_file": target, "is_complete": False}
    
    print("[Maintainer] Project Finished!")
    return {"is_complete": True}