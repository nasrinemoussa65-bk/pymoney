from datetime import datetime
from config import SOLDE_MAX

def depot(user, montant, numero):
    if user["solde"] + montant > SOLDE_MAX:
        raise ValueError("le solde dépasserait le maximum autorisé")

    user["solde"] += montant
    print("REÇU")
    print("Opération : Dépôt")
    print(f"Montant   : {montant:,} FCFA".replace(",", " "))
    print(f"Frais     : 0 FCFA")
    print(f"Solde     : {user["solde"]:,} FCFA".replace(",", " "))
    transaction_date = str(datetime.now().isoformat())
    user["historique"].append({"type": "depot", "montant": montant, "frais": 0, "date": transaction_date, "contrepartie": "", "numero": numero, "titulaire": user["titulaire"]})
