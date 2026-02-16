import os
import json
from rich.console import Console

console = Console()

OUTPUT_DIR = "outputs"


def export_payloads(payloads, mode="cli"):

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # ---------------- CLI PRINT ----------------
    if mode == "cli":

        console.print("\n[bold underline cyan]=== Generated Payloads ===[/bold underline cyan]\n")

        for p in payloads:

            console.print(f"[bold yellow][{p['type']}][/bold yellow]")
            console.print(f"[bold]Payload:[/bold] {p['payload']}")
            console.print(f"[bold]Note   :[/bold] {p['note']}")

            if "waf_detection" in p:
                console.print(f"[red]WAF Detection:[/red] {p['waf_detection']}")
                console.print(f"[green]Defense       :[/green] {p['defense_recommendation']}")

            console.print("[dim]" + "-" * 40 + "[/dim]")

    # ---------------- JSON EXPORT ----------------
    elif mode == "json":

        filepath = f"{OUTPUT_DIR}/payloads.json"

        with open(filepath, "w") as f:
            json.dump(payloads, f, indent=4)

        console.print(f"[bold green][+] Saved JSON -> {filepath}[/bold green]")

    # ---------------- TXT EXPORT ----------------
    elif mode == "txt":

        filepath = f"{OUTPUT_DIR}/payloads.txt"

        with open(filepath, "w") as f:
            for p in payloads:
                f.write(p["payload"] + "\n")

        console.print(f"[bold green][+] Saved TXT -> {filepath}[/bold green]")

    else:
        console.print("[bold red]Invalid export mode[/bold red]")
