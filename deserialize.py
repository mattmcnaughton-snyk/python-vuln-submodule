"""
Vulnerable deserialization sink in submodule. Callers from root pass user-controlled bytes.
SAST should flag: pickle.loads() on untrusted data (insecure deserialization, CWE-502).
"""
import pickle
import base64


def load_object(encoded: str):
    """Deserializes base64-encoded pickle data from caller - arbitrary code execution risk."""
    raw = base64.b64decode(encoded)  # User-controlled bytes
    return pickle.loads(raw)  # Insecure deserialization sink
