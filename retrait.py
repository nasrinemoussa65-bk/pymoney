from sorties_du_jour import sorties_du_jour
from datetime import datetime
from config import GRILLE_RETRAIT, PLAFOND_JOUR

def calculer_frais_retrait(montant):
    for plafond, frais in GRILLE_RETRAIT:
        if montant <= plafond:
            return frais
    return None

def retrait(user, montant, numero):
    frais = calculer_frais_retrait(montant)
    if frais is None:
        raise ValueError("montant trop élevé pour un retrait")
    if sorties_du_jour(user=user) + montant > PLAFOND_JOUR:
        raise ValueError("plafond journalier atteint")
    if user["solde"] < montant + frais:
        raise ValueError("solde insuffisant")

    user["solde"] -= (montant + frais)
    print("REÇU")
    print("Opération : Retrait")
    print(f"Montant   : {montant:,} FCFA".replace(",", " "))
    print(f"Frais     : {frais} FCFA")
    print(f"Solde     : {user["solde"]:,} FCFA".replace(",", " "))
    transaction_date = str(datetime.now().isoformat())
    user["historique"].append({"type": "retrait", "montant": montant, "frais": frais, "date": transaction_date, "contrepartie": "", "numero": numero, "titulaire": user["titulaire"]})
