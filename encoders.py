"""
Encoding utilities
Used to demonstrate filter bypass / obfuscation techniques
Representation only (safe)
"""

import urllib.parse
import base64


def url_encode(text):
    return urllib.parse.quote(text)


def base64_encode(text):
    return base64.b64encode(text.encode()).decode()


def hex_encode(text):
    return text.encode().hex()


def apply_encoding(payloads, method):
    """
    Applies encoding to every payload in list
    """

    if not method:
        return payloads

    for p in payloads:
        raw = p["payload"]

        if method == "url":
            p["payload"] = url_encode(raw)
            p["note"] += " | URL encoded"

        elif method == "base64":
            p["payload"] = base64_encode(raw)
            p["note"] += " | Base64 encoded"

        elif method == "hex":
            p["payload"] = hex_encode(raw)
            p["note"] += " | Hex encoded"

    return payloads
