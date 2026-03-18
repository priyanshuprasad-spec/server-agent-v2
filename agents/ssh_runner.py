from tools.ssh_tool import run_ssh_command

def ssh_runner(state):

    if state.get("done"):
        return state

    if not state.get("approved"):
        print("\n🚫 COMMAND BLOCKED")
        warning_msg = f"The command '{state['command']}' was blocked by the watcher for safety reasons."
        print(warning_msg)
        state["output"] = warning_msg
        state["done"] = True
        return state

    print("\n🚀 RUNNING...\n")

    output = run_ssh_command(
        host=state["host"],
        username=state["username"],
        auth_type=state["auth_type"],
        key_path=state.get("key_path"),
        password=state.get("password"),
        command=state["command"]
    )

    print("📄 OUTPUT:\n")
    print(output)

    state["output"] = output
    history_entry = f"[COMMAND] {state['command']}\n[OUTPUT] {output}\n"
    state["history"] = state.get("history", "") + history_entry

    return state