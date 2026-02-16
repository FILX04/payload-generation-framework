"""
Obfuscation utilities
Demonstrates WAF bypass concepts safely
String transformations only
"""

import random


def insert_comments(payload):
    """
    Example:
    SELECT -> SE/**/LECT
    """

    keywords = ["SELECT", "UNION", "OR", "AND"]

    for word in keywords:
        if word.lower() in payload.lower():
            payload = payload.replace(word, f"{word[:2]}/**/{word[2:]}")
            payload = payload.replace(word.lower(), f"{word[:2]}/**/{word[2:]}")

    return payload


def whitespace_obfuscation(payload):
    """
    Replace spaces with alternate whitespace
    """

    return payload.replace(" ", "%0a")


def mixed_case(payload):
    """
    Randomize letter casing
    """

    new_payload = ""

    for char in payload:
        if char.isalpha():
            if random.choice([True, False]):
                new_payload += char.upper()
            else:
                new_payload += char.lower()
        else:
            new_payload += char

    return new_payload


def apply_obfuscation(payloads):

    obfuscated = []

    for p in payloads:

        original = p["payload"]

        variants = [
            insert_comments(original),
            whitespace_obfuscation(original),
            mixed_case(original)
        ]

        for v in variants:

            new_entry = p.copy()

            new_entry["payload"] = v
            new_entry["note"] += " | Obfuscated variant"

            obfuscated.append(new_entry)

    return payloads + obfuscated
