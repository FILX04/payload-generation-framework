import argparse


def parse_args():

    parser = argparse.ArgumentParser(
        prog="PayloadGen",
        description="Educational Payload Template Generator (Safe • Offline • For Learning Only)"
    )

    parser.add_argument(
        "--module",
        required=True,
        choices=["xss", "sqli", "cmdi"],
        help="Select payload module"
    )

    parser.add_argument(
        "--encode",
        choices=["url", "base64", "hex"],
        help="Apply encoding"
    )

    parser.add_argument(
        "--db",
        choices=["mysql", "postgresql", "mssql"],
        default="mysql",
        help="Database type"
    )

    parser.add_argument(
        "--os",
        choices=["linux", "windows"],
        default="linux",
        help="Operating system type"
    )

    parser.add_argument(
        "--output",
        choices=["cli", "json", "txt"],
        default="cli",
        help="Output format"
    )

    parser.add_argument(
        "--obfuscate",
        action="store_true",
        help="Generate obfuscated payload variants"
    )

    parser.add_argument(
        "--defense",
        action="store_true",
        help="Show defensive analysis"
    )

    return parser.parse_args()
