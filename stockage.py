import csv
import json
import os
from donnees import comptes

COLONNES_CSV = ["date", "numero", "titulaire", "type", "montant", "frais", "contrepartie"]

def charger_comptes(chemin):
    try:
        with open(chemin, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return comptes
    except json.JSONDecodeError:
        print(f"Attention : {chemin} est corrompu, il est renommé en {chemin}.bak")
        os.replace(chemin, chemin + ".bak")
        return comptes
    
def sauvegarder_comptes(comptes, chemin):
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(comptes, f, ensure_ascii=False, indent=2)
        
def exporter_csv(comptes, chemin):
    nombre = 0
    with open(chemin, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=COLONNES_CSV)
        writer.writeheader()
        for user in comptes.values():
            writer.writerows(user["historique"])
            nombre += len(user["historique"])
    print(f"{nombre} transactions exportées.")
    return nombre
