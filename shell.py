"""
Vulnerable command execution in submodule. Callers from root pass user input.
SAST should flag: user input passed to os.system (command injection).
"""
import os


def run_command(cmd: str) -> str:
    """Executes shell command from user-controlled input - command injection."""
    os.system(cmd)  # Command injection sink
    return "ok"
