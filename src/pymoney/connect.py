from operations import operation

def connect(comptes):
    string = ""
    while string not in comptes:
        string = input("Numero de compte: ")
        if (string not in comptes):
            print("Compte introuvable.")
        else:
            print("Bienvenue ", comptes[string]["titulaire"])
    operation(comptes[string], comptes=comptes)