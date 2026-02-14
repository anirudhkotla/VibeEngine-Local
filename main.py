import os
import re
from langgraph.graph import StateGraph, END
from state import AgentState
from agents.designer import designer_node
from agents.maintainer import maintainer_node
from agents.coder import coder_node
from agents.debugger import debugger_node
from agents.executor import executor_node

# 1. Initialize Graph
builder = StateGraph(AgentState)

# 2. Add All Nodes
builder.add_node("designer", designer_node)
builder.add_node("maintainer", maintainer_node)
builder.add_node("coder", coder_node)
builder.add_node("debugger", debugger_node)
builder.add_node("executor", executor_node)

# 3. Define the Flow Logic
builder.set_entry_point("designer")
builder.add_edge("designer", "maintainer")
builder.add_edge("coder", "debugger")

# Logic: If feedback exists, fix code; otherwise, go to Maintainer
def debug_decision(state):
    if state.get("feedback") and state["retry_count"] < 2:
        return "fix"
    return "next"

builder.add_conditional_edges("debugger", debug_decision, {
    "fix": "coder",
    "next": "maintainer"
})

# Logic: Maintainer decides if project is done (Run) or needs more files (Code)
builder.add_conditional_edges("maintainer", 
    lambda x: "run" if x["is_complete"] else "code",
    {"code": "coder", "run": "executor"}
)

builder.add_edge("executor", END)

app = builder.compile()

if __name__ == "__main__":
    prompt = input("What would you like to build? ")
    safe_name = re.sub(r'\W+', '_', prompt)[:20]
    
    app.invoke({
        "prompt": prompt,
        "project_name": safe_name,
        "project_path": os.path.join(os.getcwd(), "workspace", safe_name),
        "retry_count": 0,
        "feedback": "",
        "dependencies": [],
        "workspace": {"files": {}},
        "is_complete": False
    })