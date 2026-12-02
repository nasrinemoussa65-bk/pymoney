from datetime import datetime

def depot(user, montant, numero):
    MONTANT_MIN = 100
    SOLDE_MAX = 2000000

    if user["solde"] + montant > SOLDE_MAX:
        print("Refusé : dépasse le maximum")
        return
    else:
        user["solde"] += montant
        print("REÇU")
        print("Opération : Dépôt")
        print(f"Montant   : {montant:,} FCFA".replace(",", " "))
        print(f"Frais     : 0 FCFA")
        print(f"Solde     : {user["solde"]:,} FCFA".replace(",", " "))
        transaction_date = str(datetime.now().isoformat())
        user["historique"].append({"type": "depot", "montant": montant, "frais": 0, "date": transaction_date, "contrepartie": "", "numero": numero, "titulaire": user["titulaire"]})
