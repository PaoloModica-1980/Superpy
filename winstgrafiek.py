# Imports
import subprocess
import matplotlib.pyplot as plt
import sys
import os

# Dit script toont de winst per maand in een grafiek.
# Het roept winst.py aan (in dezelfde directory) en leest de maandelijkse winst uit de output.
# De gebruiker voert een jaar in, waarna de winst per maand als staafdiagram wordt weergegeven.
# Zorg dat matplotlib geïnstalleerd is en winst.py beschikbaar.

def get_winst_per_maand(jaar):
    # Gebruik het absolute pad naar winst.py in dezelfde directory als dit script
    winst_script = os.path.join(os.path.dirname(__file__), 'winst.py')
    # Voer winst.py uit en vang de output op
    result = subprocess.run([sys.executable, winst_script, jaar], capture_output=True, text=True)
    output = result.stdout
    maanden = []
    winsten = []
    # Parseer de output van winst.py en haal de maandelijkse winsten eruit
    for line in output.splitlines():
        line = line.strip().lower()
        if any(m in line for m in [
            'januari', 'februari', 'maart', 'april', 'mei', 'juni',
            'juli', 'augustus', 'september', 'oktober', 'november', 'december']) and 'euro' in line:
            parts = line.split(':', 1)
            maand = parts[0].capitalize()
            try:
                winst = float(parts[1].replace('euro', '').replace(',', '.').strip())
            except ValueError:
                winst = 0.0
            maanden.append(maand)
            winsten.append(winst)
    return maanden, winsten

if __name__ == "__main__":
    # Vraag het jaar op en plot de winst per maand
    jaar = input("Van welk jaar wilt u de winstgrafiek zien (bijvoorbeeld 2025)?: ").strip()
    maanden, winsten = get_winst_per_maand(jaar)
    if maanden and winsten:
        plt.figure(figsize=(10,5))
        plt.bar(maanden, winsten, color='skyblue')
        plt.title(f"Winst per maand in {jaar}")
        plt.xlabel("Maand")
        plt.ylabel("Winst (euro)")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
    else:
        print("Geen winstgegevens gevonden voor het opgegeven jaar.")
