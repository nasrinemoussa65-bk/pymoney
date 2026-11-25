from sorties_du_jour import sorties_du_jour
from datetime import datetime

def retrait(user, montant):
    if sorties_du_jour(user=user) >= 1000000:
        print("Vous avez atteint le plafond pour la journée.")
        return
    
    elif montant <= 5000:
        frais = 50
    elif montant <= 20000:
        frais = 150
    elif montant <= 100000:
        frais = 400
    elif montant <= 500000:
        frais = 1000
    if frais > 500000 or user["solde"] < montant + frais or sorties_du_jour(user=user) + montant > 1000000:
        print("Refusé : solde insuffisant ou montant trop élevé")
    else:
        user["solde"] -= (montant + frais)
        print("REÇU")
        print("Opération : Retrait")
        print(f"Montant   : {montant:,} FCFA".replace(",", " "))
        print(f"Frais     : {frais} FCFA")
        print(f"Solde     : {user["solde"]:,} FCFA".replace(",", " "))
    transaction_date = str(datetime.now().isoformat())
    user["historique"].append({"type": "retrait", "montant": montant, "frais": frais, "date": transaction_date, "contrepartie": "", "numero": str(user), "titulaire": user["titulaire"]})