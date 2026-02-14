import subprocess
import sys
import os

# Standard libraries to skip in requirements.txt
STANDARD_LIBRARIES = {
    "os", "sys", "time", "random", "math", "json", "re", 
    "datetime", "collections", "itertools", "functools", 
    "subprocess", "shutil", "tkinter", "pickle", "threading"
}

def executor_node(state):
    path = state["project_path"]
    os.makedirs(path, exist_ok=True)
    
    # 1. Sync Workspace to Disk
    print(f"[Executor] Syncing files to {path}...")
    for name, content in state["workspace"].files.items():
        file_path = os.path.join(path, name)
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)

    # 2. Filter and Save requirements.txt
    raw_libs = state.get("dependencies", [])
    clean_libs = [lib.strip().lower() for lib in raw_libs if lib.strip().lower() not in STANDARD_LIBRARIES]

    if clean_libs:
        req_path = os.path.join(path, "requirements.txt")
        with open(req_path, "w", encoding="utf-8") as f:
            f.write("\n".join(clean_libs))
        print(f"📄 Created requirements.txt in {path}")

        # 3. Optional: Auto-install for the immediate run
        print(f"[Executor] Installing dependencies locally...")
        try:
            subprocess.call([sys.executable, "-m", "pip", "install"] + clean_libs)
        except Exception as e:
            print(f"⚠️ Local install failed, but requirements.txt is saved: {e}")

    # 4. Execute the Main Script
    main_file = state["plan"][0] if state["plan"] else "main.py"
    print(f"[Executor] Launching {main_file}...")
    
    try:
        # We run this so you can see the game/app immediately
        subprocess.run([sys.executable, main_file], cwd=path, shell=True)
    except Exception as e:
        print(f"❌ Execution Error: {e}")
        
    return {"is_complete": True}