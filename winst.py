# Imports
import csv
import os
import sys

# Dit programma berekent de winst per maand en de totale winst van een opgegeven jaar
# uit het bestand _Verkoop.csv. Het bestand moet in dezelfde map staan als dit script.
# Je kunt het jaar nu opgeven als argument (python winst.py 2025) of via input.

def bereken_winst_per_maand(jaar=None):
    if jaar is None:
        jaar = input("Geef het jaar op waarvoor je de winst wilt berekenen (bv. 2025): ").strip()
    verkoop_bestand = os.path.join(os.path.dirname(__file__), '_verkoop.csv')
    winst_per_maand = [0.0] * 12
    maanden = [
        "januari", "februari", "maart", "april", "mei", "juni",
        "juli", "augustus", "september", "oktober", "november", "december"
    ]
    try:
        with open(verkoop_bestand, 'r', newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    verkoopdatum = row.get('verkoopdatum', '')
                    winst = float(row['winst'])
                    # Controleer of het jaar overeenkomt en tel de winst op bij de juiste maand
                    if verkoopdatum.startswith(jaar):
                        maand = int(verkoopdatum[5:7])
                        winst_per_maand[maand - 1] += winst
                except (KeyError, ValueError, IndexError):
                    continue
        print(f"Winst per maand in {jaar}:")
        totaal_winst = sum(winst_per_maand)
        for i, winst in enumerate(winst_per_maand):
            print(f"{maanden[i]}: {winst:.2f} euro")
        print(f"Totaal winst in {jaar}: {totaal_winst:.2f} euro")
    except FileNotFoundError:
        print("Het bestand _verkoop.csv is niet gevonden.")

if __name__ == "__main__":
    jaar = sys.argv[1] if len(sys.argv) > 1 else None
    bereken_winst_per_maand(jaar)