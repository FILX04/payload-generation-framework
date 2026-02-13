from cli import parse_args
from modules.xss import generate_xss
from exporter import export_payloads


def main():
    args = parse_args()

    if args.module == "xss":
        payloads = generate_xss()
    else:
        print("Module not implemented yet.")
        return

    export_payloads(payloads, args.output)


if __name__ == "__main__":
    main()
