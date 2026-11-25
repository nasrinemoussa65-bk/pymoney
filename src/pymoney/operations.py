from depot import depot
from retrait import retrait
from transfert import transfert
from historique import historique
from stockage import sauvegarder_comptes
from stockage import exporter_csv
from analyse import statistiques

def lire_entier(message, minimum):
    try:
        montant = int(input("Montant: "))
        if montant < minimum:
            print("Refusé : montant minimum")
            return -1
    except:
        print(message)
        return -1
    return montant
    

def operations(user, comptes):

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
    print("0. Quitter")
    
    while (1):
        choix = input("Votre choix : ")
        print("--------------------------------")
        if choix == "1":
            print("Votre solde est :", user["solde"])
        elif choix == "2":
            montant = lire_entier("Montant invalide", 100)
            if montant == -1:
                continue
            depot(user=user, montant=montant)
        elif choix == "3":
            montant = lire_entier("Montant invalide", 100)
            if montant == -1:
                continue
            retrait(user=user, montant=montant)
        elif choix == "4":
            montant = lire_entier("Montant invalide", 100)
            if montant == -1:
                continue
            transfert(user=user, comptes=comptes, montant=montant)
        elif choix == "5":
            historique(user=user)
        elif choix == "6":
            exporter_csv(comptes, "comptes.csv")
        elif choix == "8":
            statistiques(comptes, user)
        elif choix == "0":
            print("Fin du programme")
            break
        else:
            print("Erreur : choix invalide")
        sauvegarder_comptes(comptes, "comptes.json")
        
    print("================================")