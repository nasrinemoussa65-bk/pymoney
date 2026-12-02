from sorties_du_jour import sorties_du_jour
from datetime import datetime
from config import PLAFOND_JOUR, SOLDE_MAX, TAUX_TRANSFERT

def calculer_frais_transfert(montant):
    return montant * TAUX_TRANSFERT // 100

def transfert(user, comptes, montant, numero):
    dest = input("Numéro du destinataire: ")
    if dest not in comptes:
        raise ValueError("destinataire introuvable")
    if dest == numero:
        raise ValueError("impossible d'envoyer de l'argent à soi-même")

    frais = calculer_frais_transfert(montant)
    if sorties_du_jour(user=user) + montant > PLAFOND_JOUR:
        raise ValueError("plafond journalier atteint")
    if user["solde"] < montant + frais:
        raise ValueError("solde insuffisant")
    if comptes[dest]["solde"] + montant > SOLDE_MAX:
        raise ValueError("le solde du destinataire dépasserait le maximum autorisé")

    user["solde"] -= (montant + frais)
    comptes[dest]["solde"] += montant
    print(f"Transfert de {montant} FCFA vers {comptes[dest]["titulaire"]} (frais : {frais} FCFA)")
    transaction_date = str(datetime.now().isoformat())
    user["historique"].append({"type": "transfert", "montant": montant, "frais": frais, "date": transaction_date, "contrepartie": dest, "numero": numero, "titulaire": user["titulaire"]})
