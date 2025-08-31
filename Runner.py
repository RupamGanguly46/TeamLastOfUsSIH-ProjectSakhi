import subprocess
import platform
import os
import signal
import atexit

child_processes = []

def run_commands_in_new_terminal(commands_group):
    """
    Runs a group of commands (list) in a new terminal window depending on the OS.
    """
    system_platform = platform.system()
    joined_commands = " && ".join(commands_group)  # run sequentially

    if system_platform == "Windows":
        process = subprocess.Popen(
            ["cmd", "/k", joined_commands],
            creationflags=subprocess.CREATE_NEW_PROCESS_GROUP
        )

    elif system_platform == "Linux":
        process = subprocess.Popen(
            ["gnome-terminal", "--", "bash", "-c", f"{joined_commands}; exec bash"],
            preexec_fn=os.setsid
        )

    elif system_platform == "Darwin":  # macOS
        process = subprocess.Popen(
            ["osascript", "-e", f'tell application "Terminal" to do script "{joined_commands}"']
        )

    else:
        print(f"Unsupported OS: {system_platform}")
        return None

    child_processes.append(process)
    return process


def cleanup():
    """ Kill all child processes when the main script exits. """
    system_platform = platform.system()
    for process in child_processes:
        try:
            if system_platform == "Windows":
                process.send_signal(signal.CTRL_BREAK_EVENT)
            else:
                os.killpg(os.getpgid(process.pid), signal.SIGTERM)
        except Exception:
            pass

atexit.register(cleanup)


if __name__ == "__main__":
    commands_file = "commands.txt"

    if not os.path.exists(commands_file):
        print(f"❌ '{commands_file}' not found. Please create it with one command per line.")
        exit(1)

    with open(commands_file, "r") as f:
        commands = [line.strip() for line in f if line.strip()]

    # group 2 commands per terminal
    grouped_commands = [commands[i:i+2] for i in range(0, len(commands), 2)]

    print("Launching grouped commands in new terminals...")

    for group in grouped_commands:
        print(f"▶ Running in terminal: {group}")
        run_commands_in_new_terminal(group)

    print("\nAll grouped commands launched. Close this script (Ctrl+C) to stop everything.")

    try:
        while True:
            pass
    except KeyboardInterrupt:
        print("\nExiting runner...")
