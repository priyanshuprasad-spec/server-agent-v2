import os
from graph.agent_graph import app

host = input("Server IP: ")
username = input("SSH Username: ")

auth_type = input("Login method (key/password): ").strip().lower()

key_path = None
password = None

if auth_type == "key":
    key_path = os.path.expanduser(input("SSH Key Path: "))
elif auth_type == "password":
    password = input("SSH Password: ")
else:
    print("Invalid auth type")
    exit()

while True:

    task = input("\n💬 What do you want the server to do? ")

    state = {
        "task": task,
        "host": host,
        "username": username,
        "auth_type": auth_type,
        "key_path": key_path,
        "password": password,
        "output": "",
        "command": "",
        "history": "",
        "last_command": "",
        "repeat_count": 0
    }

    result = app.invoke(state)

    print("\n🎯 FINAL RESULT:")
    print(result.get("output"))