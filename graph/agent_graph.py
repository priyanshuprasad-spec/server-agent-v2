from langgraph.graph import StateGraph, END

from agents.planner import planner_agent
from agents.executor import executor_agent
from agents.watcher import watcher_agent
from agents.ssh_runner import ssh_runner


def router(state):
    if state.get("done"):
        return END
    return "executor"


def ssh_router(state):
    if state.get("done"):
        return END
    return "planner"


workflow = StateGraph(dict)

workflow.add_node("planner", planner_agent)
workflow.add_node("executor", executor_agent)
workflow.add_node("watcher", watcher_agent)
workflow.add_node("ssh_runner", ssh_runner)

workflow.set_entry_point("planner")

workflow.add_edge("executor", "watcher")
workflow.add_edge("watcher", "ssh_runner")

# 🔁 CONDITIONAL LOOP BACK TO PLANNER
workflow.add_conditional_edges("ssh_runner", ssh_router)

# ✅ STOP CONDITION
workflow.add_conditional_edges("planner", router)

app = workflow.compile()