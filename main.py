from operations import operations
from stockage import charger_comptes

def main():
    string = ""
    comptes = charger_comptes("comptes.json")
    while string not in comptes:
        string = input("Numero de compte: ")
        if (string not in comptes):
            print("Compte introuvable.")
        else:
            print("Bienvenue ", comptes[string]["titulaire"])
    operations(comptes[string], comptes=comptes, numero=string)

if __name__ == "__main__":
    main()
