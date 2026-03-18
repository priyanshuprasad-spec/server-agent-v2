from langchain_core.prompts import PromptTemplate
from config import llm

executor_prompt = PromptTemplate.from_template("""
Convert this instruction into a Linux command.
If the instruction is ALREADY a valid Linux command, return it EXACTLY AS IS without adding any extra flags or arguments.

Instruction:
{step}

Return ONLY the command. No markdown, no explanation.
""")

def executor_agent(state):

    if state.get("done"):
        return state

    step = state["steps"][0]

    response = llm.invoke(executor_prompt.format(step=step))

    command = response.content.strip().replace("```bash", "").replace("```", "")

    print("\n⚙️ EXECUTOR:")
    print(command)

    state["command"] = command

    return state