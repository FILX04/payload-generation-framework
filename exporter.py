import json
import os


OUTPUT_DIR = "outputs"


def export_payloads(payloads, mode="cli"):

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # ---------------- CLI PRINT ----------------
    if mode == "cli":

        print("\n=== Generated Payloads ===")

        for p in payloads:

            print(f"\n[{p['type']}]")
            print("Payload :", p["payload"])
            print("Note    :", p["note"])

            if "waf_detection" in p:
                print("WAF Detection :", p["waf_detection"])
                print("Defense       :", p["defense_recommendation"])

    # ---------------- JSON EXPORT ----------------
    elif mode == "json":

        filepath = f"{OUTPUT_DIR}/payloads.json"

        with open(filepath, "w") as f:
            json.dump(payloads, f, indent=4)

        print(f"[+] Saved JSON -> {filepath}")

    # ---------------- TXT EXPORT ----------------
    elif mode == "txt":

        filepath = f"{OUTPUT_DIR}/payloads.txt"

        with open(filepath, "w") as f:
            for p in payloads:
                f.write(p["payload"] + "\n")

        print(f"[+] Saved TXT -> {filepath}")
