from sorties_du_jour import sorties_du_jour
from datetime import datetime

def transfert(user, comptes, montant):
    if sorties_du_jour(user=user) >= 1000000:
        print("Vous avez atteint le plafond pour la journée.")
        return
    dest = input("Numéro du destinataire: ")
    if user == comptes[dest]:
        print("Vous ne pouvez pas vous envoyez de l'argent à vous-même.")
        return
    if dest not in comptes:
        print("Numéro invalide")
        return
    frais = int(montant / 100)

    if comptes[dest]["solde"] > 2000000 or user["solde"] < montant + frais or sorties_du_jour(user=user) + montant > 1000000:
        print("Refusé : solde insuffisant ou montant trop élevé")
    else:
        user["solde"] -= (montant + frais)
        comptes[dest]["solde"] += montant
    print(f"Transfert de {montant} FCFA vers {comptes[dest]["titulaire"]} (frais : {frais} FCFA)")
    transaction_date = str(datetime.now().isoformat())
    user["historique"].append({"type": "transfert", "montant": montant, "frais": frais, "date": transaction_date, "contrepartie": dest, "numero": str(user), "titulaire": user["titulaire"]})