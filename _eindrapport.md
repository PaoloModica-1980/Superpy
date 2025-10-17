## Eindrapport superpy

## Projectoverzicht
Dit eindrapport beschrijft de ontwikkeling, werking en oplevering van het SuperPy voorraadbeheerprogramma.

## Functionaliteiten
- Inkoop van producten met uniek ID 
- Verkoop van producten op basis van ID 
- Automatische winstberekening per maand en jaar 
- Grafische weergave van winst per maand met  hulp van de module matplotlib 
- Command-line interface met duidelijke helpfunctie 
- Gebruik van emoji's voor overzichtelijkheid met hulp van de module rich 
- CSV-bestanden voor dataopslag
- Uitgebreide gebruikershandleiding 

## Installatie
Volg deze stappen om superpy te installeren:
1. Zorg dat Python 3 is geïnstalleerd
2. Installeer de benodigde pakketten:
	- `pip install matplotlib`
	- `pip install rich`
3. Zet alle bestanden in dezelfde map
4. Start een terminal in de juiste map

## Overzicht van commando's
-   `python superpyterminal.py help` Toont een overzicht van alle beschikbare commando's
-   `python superpyterminal.py inkoop` Voegt nieuwe producten toe aan de voorraad
-   `python superpyterminal.py verkoop` Verkoopt producten uit de voorraad
-   `python superpyterminal.py winst` Toont de winst per maand en totaal van een jaar
-   `python superpyterminal.py winstgrafiek` Toont de winst per maand als staafdiagram voor een gekozen jaar

## Uitleg gebruikte code voor superpy

**Korte samenvatting van `superpyterminal.py`**

Dit script is het centrale startpunt voor alle functies van Superpy. Je kiest via de command-line welk onderdeel je wilt uitvoeren (help, handleiding, inkoop, verkoop, winst, winstgrafiek).

**Code**

- Gebruikt argparse voor de CLI
- Roept de juiste module aan op basis van het gekozen commando
- Toont een help-overzicht met emoji's en kleuren via rich

```python
import argparse

def superpycli():
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="module")
    # ...subparsers voor inkoop, verkoop, winst, etc.
    args = parser.parse_args()
    if args.module == "inkoop":
        from inkoop import inkoop_cli
        inkoop_cli()
    # ...zelfde voor andere modules

if __name__ == "__main__":
    superpycli()
```

**Korte samenvatting van `inkoop.py`**

Dit script voegt nieuwe producten toe aan de voorraad en het inkoopbestand. Elk product krijgt een uniek ID en wordt opgeslagen in `_inkoop.csv` en `_voorraad.csv`.

**Code**

- Vraagt gebruiker om productnaam en prijs
- Slaat producten op in twee CSV-bestanden
- Blijft vragen tot de gebruiker stopt

```python
def add_product(product_naam, inkoop_prijs):
    inkoop_datum = datetime.today().strftime('%Y-%m-%d')
    product_id = get_next_id()
    with open('_inkoop.csv', 'a', newline='') as file:
        writer = csv.writer(file)
        if product_id == 1:
            writer.writerow(['id', 'product_naam', 'inkoop_datum', 'inkoop_prijs'])
        writer.writerow([product_id, product_naam, inkoop_datum, inkoop_prijs])
    with open('_voorraad.csv', 'a', newline='') as vfile:
        vwriter = csv.writer(vfile)
        vwriter.writerow([product_id, product_naam, inkoop_datum, inkoop_prijs])
```

**Korte samenvatting van `verkoop.py`**

Dit script regelt de verkoop van producten uit de voorraad. Het toont de voorraad, vraagt om een keuze, en schrijft verkochte producten naar `_verkoop.csv`.

**Code**

- Toont de actuele voorraad
- Verkoopt producten op basis van ID
- Slaat verkochte producten op in `_verkoop.csv`

```python
def verkoop_cli():
    with open('_voorraad.csv', 'r', newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            print(f"Item {row['id']} | {row['product_naam']} - verkoopprijs: {float(row['inkoop_prijs']) * 1.5:.2f} euro")
    # ...vraag om verkoop en schrijf naar _verkoop.csv
```

**Korte samenvatting van `winst.py`**

Dit script berekent de winst per maand en per jaar op basis van de gegevens in `_verkoop.csv`.

**Code**

- Leest verkoopdata uit `_verkoop.csv`
- Berekent winst per maand en totaal per jaar
- Print het resultaat overzichtelijk in de terminal

```python
import csv

def bereken_winst_per_maand(jaar=None):
    winst_per_maand = [0.0] * 12
    with open('_verkoop.csv', 'r', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row['verkoopdatum'].startswith(jaar):
                maand = int(row['verkoopdatum'][5:7])
                winst_per_maand[maand - 1] += float(row['winst'])
    print(winst_per_maand)

if __name__ == "__main__":
    bereken_winst_per_maand()
```

**Korte samenvatting van `winstgrafiek.py`**

Dit script toont de winst per maand als grafiek voor een gekozen jaar. Het gebruikt matplotlib en roept `winst.py` aan om de winstdata op te halen.

**Code**

- Gebruikt matplotlib voor de grafiek
- Roept winst.py aan voor de data
- Toont de winst per maand visueel

```python
import matplotlib.pyplot as plt

def get_winst_per_maand(jaar):
    # Roept winst.py aan en leest de output
    ...
    return maanden, winsten

maanden, winsten = get_winst_per_maand(jaar)
plt.bar(maanden, winsten, color='skyblue')
plt.title(f"Winst per maand in {jaar}")
plt.xlabel("Maand")
plt.ylabel("Winst (euro)")
plt.show()
```

## Testresultaten

- Alle kernfunctionaliteiten zijn handmatig getest
    - Foutafhandeling bij ongeldige invoer werkt naar behoren
    - Data wordt correct opgeslagen en uitgelezen


## Weggelaten functionaliteit

- Geen mogelijkheid om de huidige dag aan te passen (we zijn geen Doc Brown uit Back to the Future)


## Conclusie

SuperPy voldoet aan de gestelde eisen voor een command-line voorraadbeheersysteem voor mijn Computer Hardware verkoop

Het programma is stabiel, gebruiksvriendelijk en goed gedocumenteerd (voor een eerste programma)



_**Door Paolo**_