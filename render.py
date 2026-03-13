"""
Vulnerable code execution in submodule. Callers from root pass user input.
SAST should flag: user input passed to eval (code injection).
"""


def render_template(template: str) -> str:
    """Evaluates template string as Python - code injection."""
    return str(eval(template))  # Code injection sink
