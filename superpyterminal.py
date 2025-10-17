# Imports
import argparse
from rich.console import Console
import sys
import os

# Dit programma biedt een command-line interface voor voorraadbeheer.
# Je kunt modules starten voor inkoop, verkoop, winstberekening, winstgrafiek, hulp en handleiding.
# Alle submodules en csv-bestanden staan in dezelfde map als dit script.

def superpycli():
    parser = argparse.ArgumentParser(
        description="SuperPy Terminal: beheer inkoop, verkoop, winst en handleiding via de command line."
    )
    subparsers = parser.add_subparsers(dest="module", help="Module om te starten")

    # Inkoop subparser: nieuwe producten aan de voorraad toevoegen
    inkoop_parser = subparsers.add_parser("inkoop", help="nieuwe producten aan de voorraad toevoegen (inkoop)")
    # Verkoop subparser: producten verkopen
    verkoop_parser = subparsers.add_parser("verkoop", help="producten verkopen (verkoop)")
    # Winst subparser: winst per maand en totaal van een jaar
    winst_parser = subparsers.add_parser("winst", help="toon de winst per maand en totaal van een jaar")
    # Winstgrafiek subparser: toont de winst per maand als grafiek
    winstgrafiek_parser = subparsers.add_parser("winstgrafiek", help="toon de winst per maand als grafiek")
    # Help subparser: overzicht van alle opdrachten
    help_parser = subparsers.add_parser("help", help="hulp sectie")
    # Handleiding subparser: toon de handleiding in de terminal
    handleiding_parser = subparsers.add_parser("handleiding", help="toon de handleiding in de terminal")

    args = parser.parse_args()

    # Start de juiste module op basis van het gekozen subcommando
    if args.module == "inkoop":
        from inkoop import inkoop_cli as inkoop_main
        inkoop_main()
    elif args.module == "verkoop":
        from verkoop import verkoop_cli as verkoop_main
        verkoop_main()
    elif args.module == "winst":
        from winst import bereken_winst_per_maand
        bereken_winst_per_maand()
    elif args.module == "winstgrafiek":
        import subprocess
        import sys
        winstgrafiek_script = os.path.join(os.path.dirname(__file__), 'winstgrafiek.py')
        subprocess.run([sys.executable, winstgrafiek_script])
    elif args.module == "help" or args.module is None:
        console = Console()
        console.print("Opdrachten superpyterminal:", style="bold blue")
        subcommands = [
            ("help", "hulp sectie ❓"),
            ("handleiding", "toon de handleiding in de terminal ❗"),
            ("inkoop", "nieuwe producten aan de voorraad toevoegen 📦"),
            ("verkoop", "producten verkopen 🛒"),
            ("winst", "toon de winst per maand en totaal van een jaar 💰"),
            ("winstgrafiek", "toon de winst per jaar in een grafiek 📈")
        ]
        for cmd, desc in subcommands:
            console.print(f"  [bold blue]{cmd:<15}[/bold blue] ➡️  [bold bright_cyan]{desc}[/bold bright_cyan]")
    elif args.module == "handleiding":
        try:
            with open("_handleiding.txt", "r", encoding="utf-8") as f:
                print(f.read())
        except FileNotFoundError:
            print("_handleiding.txt niet gevonden.")
    else:
        parser.print_help()

if __name__ == "__main__":
    superpycli()
