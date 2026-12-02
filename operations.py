from depot import depot
from retrait import retrait
from transfert import transfert
from historique import historique
from stockage import sauvegarder_comptes
from stockage import exporter_csv
from analyse import CHEMIN_EXPORT, statistiques
from config import MONTANT_MIN

def lire_entier(message, minimum):
    while True:
        try:
            montant = int(input(message))
        except ValueError:
            print("Saisie invalide : entrez un nombre entier")
            continue
        if montant < minimum:
            print(f"Refusé : montant minimum {minimum} FCFA")
            continue
        return montant


def operations(user, comptes, numero):

    print("================= PyMoney ==================")
    print("Bienvenue sur votre application Mobile Money")
    print("============================================")
    print(f"Titulaire : {user["titulaire"]}")

    while (1):
        print("--------------------------------")
        print("1. Solde")
        print("2. Dépôt")
        print("3. Retrait")
        print("4. Transfert")
        print("5. Historique ")
        print("6. Exporter toutes les transactions en CSV")
        print("8. Mes statistiques")
        print("0. Quitter")
        choix = input("Votre choix : ")
        print("--------------------------------")
        if choix == "1":
            print("Votre solde est :", user["solde"])
        elif choix == "2":
            montant = lire_entier("Montant: ", MONTANT_MIN)
            try:
                depot(user=user, montant=montant, numero=numero)
            except ValueError as e:
                print("Refusé :", e)
        elif choix == "3":
            montant = lire_entier("Montant: ", MONTANT_MIN)
            try:
                retrait(user=user, montant=montant, numero=numero)
            except ValueError as e:
                print("Refusé :", e)
        elif choix == "4":
            montant = lire_entier("Montant: ", MONTANT_MIN)
            try:
                transfert(user=user, comptes=comptes, montant=montant, numero=numero)
            except ValueError as e:
                print("Refusé :", e)
        elif choix == "5":
            historique(user=user, comptes=comptes)
        elif choix == "6":
            exporter_csv(comptes, CHEMIN_EXPORT)
        elif choix == "8":
            statistiques(comptes, numero)
        elif choix == "0":
            print("Fin du programme")
            break
        else:
            print("Erreur : choix invalide")
        sauvegarder_comptes(comptes, "comptes.json")

    print("================================")
