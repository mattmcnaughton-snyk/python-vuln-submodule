# shared_lib: this package lives in its own git repo and is used as a submodule.
# Vulnerable sinks are here; sources are in the parent repo (main.py, app/web.py).
from shared_lib import database, shell, render, deserialize, file_handler, http_client

__all__ = ["database", "shell", "render", "deserialize", "file_handler", "http_client"]
