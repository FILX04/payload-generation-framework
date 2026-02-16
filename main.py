from modules.cmdi import generate_cmdi
from modules.sqli import generate_sqli
from modules.xss import generate_xss
from obfuscator import apply_obfuscation
from defense import apply_defense_analysis
from cli import parse_args
from exporter import export_payloads
from encoders import apply_encoding
from rich.console import Console
from rich.panel import Panel

def main():

    console = Console()

    console.print(
        Panel.fit(
            "[bold cyan]PayloadGen[/bold cyan] — Educational Payload Generator\n"
            "[green]XSS | SQLi | Command Injection[/green]\n"
            "[yellow]Safe • Offline • For Learning Only[/yellow]",
            title="[bold red]⚡ Offensive Security Tool ⚡[/bold red]",
            subtitle="[bold magenta]By Filzah Nazir[/bold magenta]",
            padding=(1, 4)
        )
    )

    # Parse CLI arguments
    args = parse_args()

    # Generate payloads based on module
    if args.module == "xss":
        payloads = generate_xss()
    elif args.module == "sqli":
        payloads = generate_sqli(db=args.db)
    elif args.module == "cmdi":
        payloads = generate_cmdi(os_type=args.os)
    else:
        console.print("[bold red]Invalid module selected[/bold red]")
        return

    # Apply encoding if specified
    payloads = apply_encoding(payloads, args.encode)

    # Apply obfuscation if flag set
    if args.obfuscate:
        payloads = apply_obfuscation(payloads)

    # Apply defensive analysis if flag set
    if args.defense:
        payloads = apply_defense_analysis(payloads)

    # Export results
    export_payloads(payloads, args.output)

if __name__ == "__main__":
    main()
