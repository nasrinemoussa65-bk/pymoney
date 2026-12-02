from depot import depot
from retrait import retrait
from transfert import transfert
from historique import historique
from stockage import sauvegarder_comptes
from stockage import exporter_csv
from analyse import statistiques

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
    print("--------------------------------")
    print("1. Solde")
    print("2. Dépôt")
    print("3. Retrait")
    print("4. Transfert")
    print("5. Historique ")
    print("6. Exporter toutes les transactions en CSV")
    print("8. Mes statistiques")
    print("0. Quitter")
    
    while (1):
        choix = input("Votre choix : ")
        print("--------------------------------")
        if choix == "1":
            print("Votre solde est :", user["solde"])
        elif choix == "2":
            montant = lire_entier("Montant: ", 100)
            depot(user=user, montant=montant, numero=numero)
        elif choix == "3":
            montant = lire_entier("Montant: ", 100)
            retrait(user=user, montant=montant, numero=numero)
        elif choix == "4":
            montant = lire_entier("Montant: ", 100)
            transfert(user=user, comptes=comptes, montant=montant, numero=numero)
        elif choix == "5":
            historique(user=user)
        elif choix == "6":
            exporter_csv(comptes, "comptes.csv")
        elif choix == "8":
            statistiques(comptes, numero)
        elif choix == "0":
            print("Fin du programme")
            break
        else:
            print("Erreur : choix invalide")
        sauvegarder_comptes(comptes, "comptes.json")
        
    print("================================")
