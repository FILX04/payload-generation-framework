from cli import parse_args
from modules.xss import generate_xss


def main():
    args = parse_args()

    if args.module == "xss":
        payloads = generate_xss()
    else:
        print("Module not implemented yet.")
        return

    # simple print for now (exporter comes later)
    print("\n=== Generated Payloads ===")

    for p in payloads:
        print(f"\n[{p['type']}]")
        print("Payload :", p["payload"])
        print("Note    :", p["note"])
        print("Defense :", p["defense_note"])


if __name__ == "__main__":
    main()
