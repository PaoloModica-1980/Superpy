# Imports
import csv
import os
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP

# Dit programma regelt de verkoop van producten uit de voorraad.
# Het leest uit _Voorraad.csv, toont de voorraad, vraagt of een product gekocht moet worden,
# berekent de verkoopprijs en winst, en schrijft verkochte producten naar _Verkoop.csv.
# Alle bestanden staan in dezelfde map als dit script.

# Pad naar het voorraadbestand in dezelfde map als dit script
VOORRAAD_FILENAME = os.path.join(os.path.dirname(__file__), '_voorraad.csv')
# Pad naar het verkoopbestand in dezelfde map als dit script
VERKOOP_FILENAME = os.path.join(os.path.dirname(__file__), '_verkoop.csv')

# Toon alle regels uit _Voorraad.csv bij het opstarten
def verkoop_cli():
    while True:
        # Controleer of het voorraadbestand bestaat
        if not os.path.exists(VOORRAAD_FILENAME):
            print("_voorraad.csv niet gevonden.")
            return
        producten = []
        # Lees de voorraad in en toon de producten met verkoopprijs
        with open(VOORRAAD_FILENAME, 'r', newline='') as file:
            reader = csv.DictReader(file)
            print("Huidige voorraad:")
            for row in reader:
                try:
                    # Verkoopprijs is 1.5x de inkoopprijs, afgerond op 2 decimalen
                    verkoop_prijs = Decimal(str(row['inkoop_prijs'])) * Decimal('1.5')
                    verkoop_prijs = verkoop_prijs.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
                    verkoop_prijs_str = f"{verkoop_prijs:.2f}"
                except (KeyError, ValueError):
                    verkoop_prijs_str = 'Onbekend'
                id_str = row.get('id', 'Onbekend')
                print(f"Item {id_str} | {row['product_naam']} - verkoopprijs: {verkoop_prijs_str} euro")
                producten.append(row)
        if not producten:
            print("Er zijn geen producten meer in de voorraad.")
            break
        # Vraag of een product gekocht moet worden
        keuze = input("Wilt u een product kopen? (j/n): ").strip().lower()
        if keuze == 'j':
            item_id = input("Voer het itemnummer in dat u wilt kopen: ").strip()
            gevonden = [p for p in producten if p.get('id', '') == item_id]
            if gevonden:
                # Bereken verkoopprijs en winst
                verkoop_prijs = Decimal(str(gevonden[0]['inkoop_prijs'])) * Decimal('1.5')
                verkoop_prijs = verkoop_prijs.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
                verkoop_prijs_str = f"{verkoop_prijs:.2f}"
                print(f"{gevonden[0]['product_naam']} is beschikbaar en kan gekocht worden.")
                print(f"Dat is dan {verkoop_prijs_str} euro.")
                # Verwijder het product uit de voorraad
                producten_nieuw = [p for p in producten if p.get('id', '') != item_id]
                with open(VOORRAAD_FILENAME, 'w', newline='') as file:
                    writer = csv.DictWriter(file, fieldnames=producten[0].keys())
                    writer.writeheader()
                    writer.writerows(producten_nieuw)
                # Voeg het product toe aan _Verkoop.csv met alle relevante gegevens
                verkoop_header = ['id', 'product_naam', 'inkoop_datum', 'inkoop_prijs', 'verkoop_prijs', 'winst', 'verkoopdatum']
                winst = verkoop_prijs - Decimal(str(gevonden[0]['inkoop_prijs']))
                winst = winst.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
                verkoop_row = {
                    'product_naam': gevonden[0]['product_naam'],
                    'inkoop_datum': gevonden[0]['inkoop_datum'],
                    'inkoop_prijs': gevonden[0]['inkoop_prijs'],
                    'verkoop_prijs': verkoop_prijs_str,
                    'winst': f"{winst:.2f}",
                    'verkoopdatum': datetime.today().strftime('%Y-%m-%d')
                }
                # Voeg een id toe aan verkoopbestand
                if not os.path.exists(VERKOOP_FILENAME) or os.path.getsize(VERKOOP_FILENAME) == 0:
                    verkoop_row['id'] = '1'
                    with open(VERKOOP_FILENAME, 'w', newline='') as vfile:
                        vwriter = csv.DictWriter(vfile, fieldnames=verkoop_header)
                        vwriter.writeheader()
                        vwriter.writerow(verkoop_row)
                else:
                    with open(VERKOOP_FILENAME, 'r', newline='') as vfile:
                        vreader = csv.DictReader(vfile)
                        verkoop_rows = list(vreader)
                    verkoop_row['id'] = str(len(verkoop_rows) + 1)
                    with open(VERKOOP_FILENAME, 'a', newline='') as vfile:
                        vwriter = csv.DictWriter(vfile, fieldnames=verkoop_header)
                        vwriter.writerow(verkoop_row)
            else:
                print(f"Itemnummer {item_id} is niet gevonden in de voorraad.")
        else:
            print("Programma wordt afgesloten.")
            break

# Code alleen uitgevoerd wanneer het bestand rechtstreeks wordt uitgevoerd, en niet wanneer het wordt geïmporteerd
if __name__ == "__main__":
    verkoop_cli()

