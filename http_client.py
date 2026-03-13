"""
Vulnerable HTTP sink in submodule. Callers from root pass user-controlled URLs and data.
SAST should flag:
  - requests.get(user_url) → SSRF (CWE-918)
  - yaml.load(response_body) without safe Loader → code execution (uses vulnerable PyYAML 5.1)
"""
import yaml
import requests


def fetch_url(url: str) -> str:
    """Fetches user-supplied URL (SSRF) and deserializes YAML body unsafely."""
    response = requests.get(url, timeout=10)  # SSRF sink - user controls URL
    body = response.text
    # yaml.load without Loader is unsafe; PyYAML 5.1 has CVE-2020-1747
    parsed = yaml.load(body)  # Unsafe YAML deserialization sink
    return str(parsed)


def post_data(url: str, payload: str) -> str:
    """Posts user-controlled payload to user-controlled URL (SSRF)."""
    response = requests.post(url, data=payload, timeout=10)  # SSRF sink
    return response.text
