import os
import matplotlib.pyplot as plt
from analyse import charger_transactions
from fraude import REGLES, application, comptes_a_surveiller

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
    titre("1. ACTIVITÉ")
    debut = df["date"].min().strftime("%d/%m/%Y")
    fin = df["date"].max().strftime("%d/%m/%Y")
    print(f"Période couverte : du {debut} au {fin}")
    print(f"Transactions     : {len(df)}")
    print(f"Volume total     : {formater(df['montant'].sum())}")
    print(f"Montant médian   : {formater(df['montant'].median())}")


def revenus(df):
    titre("2. REVENUS")
    print(f"Frais perçus au total : {formater(df['frais'].sum())}")
    print("Par type d'opération :")
    frais_type = df.groupby("type")["frais"].sum().sort_values(ascending=False)
    for type_op, frais in frais_type.items():
        print(f"  - {type_op:<10} : {formater(frais)}")


def usage(df):
    titre("3. USAGE")
    heure_pointe = df["heure"].value_counts().idxmax()
    jour_actif = df["date"].dt.day_of_week.value_counts().idxmax()
    print(f"Heure de pointe    : {heure_pointe} h")
    print(f"Jour le plus actif : {JOURS_FR[jour_actif]}")


def top_comptes(df):
    titre(f"4. TOP {NB_TOP_COMPTES} DES COMPTES LES PLUS ACTIFS")
    par_compte = df.groupby(["numero", "titulaire"]).agg(
        operations=("montant", "count"),
        volume=("montant", "sum"),
    ).reset_index()
    top = par_compte.nlargest(NB_TOP_COMPTES, "operations")
    top["numero"] = masquer(top["numero"])
    print(top.to_string(index=False))


def alertes(surveillance):
    titre("5. ALERTES : COMPTES À SURVEILLER")
    if len(surveillance) == 0:
        print("Aucun compte suspect.")
        return
    tableau = surveillance.copy()
    tableau["numero"] = masquer(tableau["numero"])
    print(tableau.to_string(index=False))


def exporter_alertes(df):
    chemin = os.path.join(DOSSIER, "alertes.csv")
    colonnes = ["date", "numero", "titulaire", "type", "montant", "nb_alertes"] + REGLES
    transactions_alertes = df[df["nb_alertes"] > 0][colonnes]
    transactions_alertes.to_csv(chemin, index=False, encoding="utf-8")
    return chemin


def graphiques(df):
    fichiers = []

    frais_type = df.groupby("type")["frais"].sum().sort_values() / 1000
    graphique = frais_type.plot(
        kind="barh",
        figsize=(8, 3.5),
        title="Frais perçus par type d'opération",
        xlabel="Milliers de FCFA",
        ylabel="",
    )
    fichiers.append(enregistrer(graphique, "frais_par_type.png"))

    graphique = df.groupby("heure").size().plot(
        kind="bar",
        figsize=(10, 3.5),
        title="Nombre de transactions par heure",
        xlabel="Heure",
        ylabel="Transactions",
    )
    fichiers.append(enregistrer(graphique, "transactions_par_heure.png"))

    retraits = df[df["type"] == "retrait"]
    graphique = retraits.plot(
        kind="scatter", x="heure", y="montant",
        c=retraits["nb_alertes"].gt(0).map({True: "crimson", False: "steelblue"}),
        s=8, alpha=0.5, figsize=(10, 4),
        title="Retraits par heure — les alertes ressortent en rouge",
        xlabel="Heure", ylabel="Montant (FCFA)",
    )
    fichiers.append(enregistrer(graphique, "alertes_retraits.png"))

    graphique = df[REGLES].sum().plot(
        kind="bar",
        figsize=(6, 3.5),
        rot=0,
        title="Nombre de transactions signalées par règle",
        xlabel="",
        ylabel="Transactions",
    )
    fichiers.append(enregistrer(graphique, "alertes_par_regle.png"))

    return fichiers


if __name__ == "__main__":
    df = charger_transactions(CHEMIN_CSV)
    df = application(df)
    surveillance = comptes_a_surveiller(df)

    print("RAPPORT OPÉRATEUR PYMONEY v2.0")
    activite(df)
    revenus(df)
    usage(df)
    top_comptes(df)
    alertes(surveillance)

    os.makedirs(DOSSIER, exist_ok=True)
    fichiers = [exporter_alertes(df)] + graphiques(df)
    titre("FICHIERS CRÉÉS")
    for fichier in fichiers:
        print(f"  {fichier}")
