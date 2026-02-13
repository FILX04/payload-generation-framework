from cli import parse_args


def main():
    args = parse_args()

    print("\n[+] CLI Working!")
    print("Module :", args.module)
    print("Encode :", args.encode)
    print("DB     :", args.db)
    print("OS     :", args.os)
    print("Output :", args.output)


if __name__ == "__main__":
    main()

