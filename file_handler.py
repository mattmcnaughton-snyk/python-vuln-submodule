"""
Vulnerable file access sink in submodule. Callers from root pass user-controlled paths.
SAST should flag: open() on unsanitized user path (path traversal, CWE-22).
"""


def read_file(path: str) -> str:
    """Reads file at user-supplied path - path traversal sink."""
    with open(path) as f:  # Path traversal sink
        return f.read()


def write_file(path: str, content: str) -> None:
    """Writes content to user-supplied path - path traversal sink."""
    with open(path, "w") as f:  # Path traversal sink
        f.write(content)
