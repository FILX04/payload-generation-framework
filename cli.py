import argparse


def parse_args():
    parser = argparse.ArgumentParser(
        prog="PayloadGen",
        description="Educational Payload Template Generator (Safe • Offline • For Learning Only)"
    )

    # required
    parser.add_argument(
        "--module",
        required=True,
        choices=["xss", "sqli", "cmdi"],
        help="Select payload module"
    )

    # optional
    parser.add_argument(
        "--encode",
        choices=["url", "base64", "hex"],
        help="Apply encoding to payloads"
    )

    parser.add_argument(
       "--obfuscate",
       action="store_true",
       help="Generate obfuscated payload variants"
    )

    parser.add_argument(
        "--db",
        choices=["mysql", "postgresql", "mssql"],
        default="mysql",
        help="Database type (SQLi module)"
    )

    parser.add_argument(
        "--os",
        choices=["linux", "windows"],
        default="linux",
        help="OS type (Command Injection module)"
    )

    parser.add_argument(
        "--output",
        choices=["cli", "json", "txt"],
        default="cli",
        help="Output format"
    )

    return parser.parse_args()
