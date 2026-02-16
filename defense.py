"""
Defensive analysis module
Explains why payloads get detected and blocked
Educational only
"""


def analyze_payload(payload):

    defense_info = []

    lower = payload.lower()

    # XSS detection
    if "<script>" in lower:
        defense_info.append("Detected as XSS by signature-based WAF")
        defense_info.append("Defense: Use output encoding and CSP")

    if "alert(" in lower:
        defense_info.append("JavaScript execution pattern detected")
        defense_info.append("Defense: Input sanitization and CSP")

    # SQLi detection
    if "union" in lower or "select" in lower:
        defense_info.append("SQL keyword pattern detected")
        defense_info.append("Defense: Use prepared statements")

    if "or 1=1" in lower:
        defense_info.append("Authentication bypass pattern detected")
        defense_info.append("Defense: Parameterized queries")

    # Command injection detection
    if ";" in payload or "&&" in payload:
        defense_info.append("Command separator detected")
        defense_info.append("Defense: Use safe subprocess execution")

    if "`" in payload:
        defense_info.append("Subshell execution attempt detected")
        defense_info.append("Defense: Escape shell metacharacters")

    if not defense_info:
        defense_info.append("No obvious signature detected")
        defense_info.append("Defense: Use allowlist validation")

    return defense_info


def apply_defense_analysis(payloads):

    for p in payloads:

        analysis = analyze_payload(p["payload"])

        p["waf_detection"] = analysis[0]
        p["defense_recommendation"] = analysis[1]

    return payloads
