
import os
import time
import random
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

c = Console()

def boot():
    os.system("clear")
    c.print("[bold green]")
    c.print(r"""
 __   __ _____  __  _______  ____   ____  _
 \ \ / /| ____| \ \/ /_   _|/ ___| / ___|| |
  \ V / |  _|    \  /  | |  \___ \| |    | |
   | |  | |___   /  \  | |   ___) | |___ | |___
   |_|  |_____| /_/\_\ |_|  |____/ \____||_____|
    """)
    c.print("[bold green]VEXTOOL 2.0[/bold green]")
    c.print("[dim]MOBILE CYBERSECURITY CONSOLE[/dim]\n")

    messages = [
        "Initializing terminal...",
        "Loading security modules...",
        "Checking network tools...",
        "Preparing dashboard...",
        "System ready."
    ]

    for msg in messages:
        c.print(f"[green][+][/green] {msg}")
        time.sleep(0.5)

    c.print("\n[bold green]ACCESS GRANTED[/bold green]")
    time.sleep(1)

def menu():
    while True:
        os.system("clear")
        c.print(Panel(
            "[bold green]VEXTOOL 2.0[/bold green]\n"
            "[dim]CYBERSECURITY TOOLKIT[/dim]",
            border_style="green"
        ))

        options = [
            "1. System information",
            "2. Network diagnostics",
            "3. DNS lookup",
            "4. Domain information",
            "5. Security learning lab",
            "0. Exit"
        ]

        for item in options:
            c.print(item, style="green")

        choice = Prompt.ask("\n[green]vextool[/green]")

        if choice == "1":
            os.system("uname -a; uptime; df -h")
        elif choice == "2":
            os.system("ip addr; ip route")
        elif choice == "3":
            domain = Prompt.ask("Domain")
            if domain.replace(".", "").replace("-", "").isalnum():
                os.system("dig " + domain)
            else:
                c.print("[red]Invalid domain[/red]")
        elif choice == "4":
            domain = Prompt.ask("Domain")
            if domain.replace(".", "").replace("-", "").isalnum():
                os.system("whois " + domain)
            else:
                c.print("[red]Invalid domain[/red]")
        elif choice == "5":
            c.print("[green]Practice cybersecurity legally using systems you own or authorized labs.[/green]")
        elif choice == "0":
            break

        Prompt.ask("\nPress Enter to continue")

boot()
menu()

