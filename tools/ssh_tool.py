import subprocess
import os
import sys

def run_ssh_command(host, username, auth_type, key_path=None, password=None, command=""):

    if auth_type == "key":
        key_path = os.path.expanduser(key_path)
        ssh_cmd = [
            "ssh",
            "-o", "StrictHostKeyChecking=no",
            "-i", key_path,
            f"{username}@{host}",
            command
        ]

    elif auth_type == "password":
        ssh_cmd = [
            "sshpass",
            "-p", password,
            "ssh",
            "-o", "StrictHostKeyChecking=no",
            f"{username}@{host}",
            command
        ]

    else:
        raise ValueError("Invalid auth_type. Use 'key' or 'password'.")

    output_lines = []

    process = subprocess.Popen(
        ssh_cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True
    )

    for line in process.stdout:
        print(line, end="", flush=True)
        output_lines.append(line)

    process.wait()

    return "".join(output_lines).strip()