import os 
import matplotlib.pyplot as plt
from analyse import charger_transactions
from fraude import REGLES, application, compte_a_surveiller 

CHEMIN_CSV = "transactions.csv"
DOSSIER = "rapport"
NB_TOP_COMPTES = 5
JOURS_FR = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]


def formater(montant):
    
    return f"{int(montant):,} FCFA".replace(",", " ")


def masquer(numeros):
    
    return numeros.str[:2] + "****" + numeros.str[-4:]


def titre(texte):
  
    print()
    print("=" * 50)
    print(texte)
    print("=" * 50)


def enregistrer(graphique, nom_fichier):
    
    chemin = os.path.join(DOSSIER, nom_fichier)
    figure = graphique.get_figure()
    figure.savefig(chemin, dpi=150, bbox_inches="tight")
    plt.close(figure)
    return chemin

def activite(df):
