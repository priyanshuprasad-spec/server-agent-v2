from langchain_core.prompts import PromptTemplate
from config import llm

planner_prompt = PromptTemplate.from_template("""
You are a DevOps autonomous agent.

GOAL:
{task}

HISTORY:
{history}

Decide what to do next.

Rules:
- If goal is achieved and verified → return DONE
- If installing a service, always start and enable the service next.
- Always verify your actions were successful before returning DONE.
- NEVER use interactive editors like nano, vim, or vi. Use non-interactive commands like echo, cat, sed, or tee to write/edit files.
- NEVER repeat the same command twice. If the last command already confirmed success, return DONE.
- Return ONE next shell command
- No explanation
- No markdown
""")

def planner_agent(state):

    response = llm.invoke(planner_prompt.format(
        task=state["task"],
        history=state.get("history", "")
    ))

    decision = response.content.strip()

    print("\n🧠 PLANNER DECISION:")
    print(decision)

    # Detect safety refusals or multi-line conversational responses
    if "I'm sorry" in decision or "I cannot" in decision or "I can't" in decision:
        print("\n🛑 LLM REFUSAL DETECTED")
        state["done"] = True
        state["output"] = decision
        return state

    # Detect placeholder commands like: systemctl start <service_name>
    if "<" in decision and ">" in decision:
        print("\n⚠️  PLACEHOLDER COMMAND DETECTED — LLM generated a template, not a real command.")
        state["done"] = True
        state["output"] = f"The agent generated an invalid placeholder command: {decision}"
        return state

    if "DONE" in decision.upper():
        state["done"] = True
        return state

    # Detect repeated same command - force exit if stuck
    last_cmd = state.get("last_command", "")
    repeat_count = state.get("repeat_count", 0)

    if decision.strip() == last_cmd.strip():
        repeat_count += 1
    else:
        repeat_count = 0

    state["repeat_count"] = repeat_count
    state["last_command"] = decision

    if repeat_count >= 3:
        print("\n⚠️  REPEATED COMMAND DETECTED — Assuming task is complete.")
        state["done"] = True
        return state

    state["steps"] = [decision]
    state["step_index"] = 0
    state["done"] = False

    return state