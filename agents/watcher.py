import re

BLOCKLIST = [
    r"rm\s+-rf\s+/",
    r"mkfs",
    r"shutdown",
    r"reboot",
    r"dd\s+if=",
    r":\(\)\{.*\};:",
    # Interactive commands not usable over non-TTY SSH
    r"^\s*(sudo\s+)?nano\b",
    r"^\s*(sudo\s+)?vim?\b",
    r"^\s*(sudo\s+)?top\b",
    r"^\s*(sudo\s+)?less\b",
]

def watcher_agent(state):

    if state.get("done"):
        return state

    command = state["command"].strip()

    print("\n👀 WATCHER:", command)

    for pattern in BLOCKLIST:
        if re.search(pattern, command):
            print("❌ BLOCKED")
            state["approved"] = False
            return state

    print("✅ APPROVED")
    state["approved"] = True
    return state