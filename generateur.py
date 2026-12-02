"""Générateur de fausses transactions pour tester et analyser PyMoney."""
import random
from datetime import datetime, timedelta
from donnees import comptes
from historique import historique
from retrait import calculer_frais_retrait
from transfert import calculer_frais_transfert

TYPES = ["depot", "retrait", "transfert"]
POIDS = [50, 35, 15]

def date_aleatoire(jours):
    """Renvoie une date ISO aléatoire dans les `jours` derniers jours."""
    aujourdhui = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    minutes = random.randint(1, jours * 24 * 60)
    return (aujourdhui - timedelta(minutes=minutes)).isoformat()

def generer_transactions(comptes, n, jours=30, graine=None):
    """Ajoute n transactions aléatoires aux historiques des comptes."""
    random.seed(graine)
    for i in range(n):
        numero = random.choice(list(comptes))
        type_op = random.choices(TYPES, weights=POIDS)[0]
        montant = random.randint(1, 1000) * 100
        frais = 0
        contrepartie = ""
        if type_op == "retrait":
            frais = calculer_frais_retrait(montant)
        elif type_op == "transfert":
            frais = calculer_frais_transfert(montant)
            autres = list(comptes)
            autres.remove(numero)
            contrepartie = random.choice(autres)
        comptes[numero]["historique"].append({"type": type_op, "montant": montant, "frais": frais, "date": date_aleatoire(jours), "contrepartie": contrepartie, "numero": numero, "titulaire": comptes[numero]["titulaire"]})

if __name__ == "__main__":
    generer_transactions(comptes, 20)
    for compte in comptes.values():
        print(compte["titulaire"])
        historique(user=compte, comptes=comptes)
