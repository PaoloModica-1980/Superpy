# Imports
import csv
import os
from datetime import datetime

# Dit programma voegt nieuwe producten toe aan de voorraad en het inkoopbestand.
# De gebruiker wordt gevraagd om een productnaam en inkoopprijs.
# De gegevens worden opgeslagen in _Inkoop.csv en _Voorraad.csv in dezelfde map als dit script.

FILENAME = os.path.join(os.path.dirname(__file__), '_inkoop.csv')
VOORRAAD_FILENAME = os.path.join(os.path.dirname(__file__), '_voorraad.csv')

# Genereer een nieuw ID voor elk product
def get_next_id():
    if not os.path.exists(FILENAME):
        return 1
    with open(FILENAME, 'r', newline='') as file:
        reader = csv.reader(file)
        rows = list(reader)
        return len(rows) if rows else 1

# Voeg een product toe aan de csv-bestanden
# Slaat productnaam, inkoopprijs en inkoopdatum op
# Schrijft naar _Inkoop.csv en _Voorraad.csv

def add_product(product_naam, inkoop_prijs):
    inkoop_datum = datetime.today().strftime('%Y-%m-%d')
    product_id = get_next_id()
    # Schrijven naar _Inkoop.csv
    with open(FILENAME, 'a', newline='') as file:
        writer = csv.writer(file)
        if product_id == 1:
            writer.writerow(['id', 'product_naam', 'inkoop_datum', 'inkoop_prijs'])
        writer.writerow([product_id, product_naam, inkoop_datum, inkoop_prijs])
    # Schrijven naar _Voorraad.csv
    voorraad_header = ['id', 'product_naam', 'inkoop_datum', 'inkoop_prijs']
    write_header = not os.path.exists(VOORRAAD_FILENAME) or os.path.getsize(VOORRAAD_FILENAME) == 0
    with open(VOORRAAD_FILENAME, 'a', newline='') as vfile:
        vwriter = csv.writer(vfile)
        if write_header:
            vwriter.writerow(voorraad_header)
        vwriter.writerow([product_id, product_naam, inkoop_datum, inkoop_prijs])
    print(f"Product toegevoegd met ID {product_id} (saved to _inkoop.csv and _voorraad.csv)")

# Command-line interface voor het toevoegen van producten
# Na elk toegevoegd product wordt opnieuw gevraagd of je een product wilt toevoegen

def inkoop_cli():
    while True:
        print("Nieuw artikel toevoegen")
        eerste_keuze = input("Wilt u een product toevoegen? (j/n): ").strip().lower()
        if eerste_keuze != 'j':
            print("Einde programma")
            break
        product_naam = input("Product naam: ")
        inkoop_prijs = input("Inkoop prijs: ")
        try:
            inkoop_prijs = float(inkoop_prijs)
        except ValueError:
            print("Invalid price. Please enter a number.")
            continue
        add_product(product_naam, inkoop_prijs)
        # Hierna direct opnieuw de hoofdvraag stellen

# Entry point: start de CLI als het script direct wordt uitgevoerd
if __name__ == "__main__":
    inkoop_cli()