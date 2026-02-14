import os
import shutil

def clear_workspace():
    folder = 'workspace'
    if os.path.exists(folder):
        print(f"🧹 Clearing /{folder}...")
        for item in os.listdir(folder):
            path = os.path.join(folder, item)
            shutil.rmtree(path) if os.path.isdir(path) else os.unlink(path)
    else:
        os.makedirs(folder)

if __name__ == "__main__":
    clear_workspace()