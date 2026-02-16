from cli import parse_args
from modules.xss import generate_xss
from exporter import export_payloads
from encoders import apply_encoding
from modules.cmdi import generate_cmdi
from modules.sqli import generate_sqli
from obfuscator import apply_obfuscation
from defense import apply_defense_analysis

def main():
    args = parse_args()

    if args.module == "xss":
        payloads = generate_xss()

    elif args.module == "sqli":
        payloads = generate_sqli(db=args.db)

    elif args.module == "cmdi":
        payloads = generate_cmdi(os_type=args.os)

    else:
        print("Invalid module")
        return

    payloads = apply_encoding(payloads, args.encode)

    if args.obfuscate:
        payloads = apply_obfuscation(payloads)

   
    if args.defense:
        payloads = apply_defense_analysis(payloads)

    export_payloads(payloads, args.output)


if __name__ == "__main__":
    main()
