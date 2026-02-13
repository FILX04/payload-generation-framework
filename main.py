from cli import parse_args
from modules.xss import generate_xss
from exporter import export_payloads
from encoders import apply_encoding
from modules.sqli import generate_sqli

def main():
    args = parse_args()

    if args.module == "xss":
        payloads = generate_xss()

    elif args.module == "sqli":
        payloads = generate_sqli(db=args.db)

    else:
        print("Module not implemented yet.")
        return

    payloads = apply_encoding(payloads, args.encode)
    export_payloads(payloads, args.output)


if __name__ == "__main__":
    main()
