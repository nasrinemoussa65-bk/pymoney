import os
import matplotlib.pyplot as plt
from analyse import charger_transactions
from fraude import REGLES, application, comptes_a_surveiller

CHEMIN_CSV = "transactions.csv"
DOSSIER = "rapport"
NB_TOP_COMPTES = 5
JOURS_FR = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]


def formater_montant(montant):
    return f"{int(montant):,} FCFA".replace(",", " ")


def masquer(numeros):
    return numeros.str[:2] + "****" + numeros.str[-4:]


def titre(texte):
    print()
    print("=" * 30)
    print(texte)
    print("=" * 30)


def enregistrer(graphique, nom_fichier):
    chemin = DOSSIER + "/" + nom_fichier
    figure = graphique.get_figure()
    figure.savefig(chemin, dpi=150, bbox_inches="tight")
    plt.close(figure)


def activite(df):
    titre("1. Activité")
    debut = df["date"].min().strftime("%d/%m/%Y")
    fin = df["date"].max().strftime("%d/%m/%Y")
    print(f"Période : du {debut} au {fin}")
    print(f"Transactions : {len(df)}")
    print(f"Volume total : {formater_montant(df['montant'].sum())}")
    print(f"Montant médian : {formater_montant(df['montant'].median())}")


def revenus(df):
    titre("2. Revenus")
    print(f"Frais perçus au total : {formater_montant(df['frais'].sum())}")
    frais_type = df.groupby("type")["frais"].sum().sort_values(ascending=False)
    for type_op, frais in frais_type.items():
        print(f"{type_op} : {formater_montant(frais)}")


def usage(df):
    titre("3. Usage")
    heure_pointe = df["heure"].value_counts().idxmax()
    jour_actif = df["date"].dt.day_of_week.value_counts().idxmax()
    print(f"Heure de pointe : {heure_pointe} h")
    print(f"Jour le plus actif : {JOURS_FR[jour_actif]}")


def top_comptes(df):
    titre("4. Top comptes")
    par_compte = df.groupby(["numero", "titulaire"]).agg(
        operations=("montant", "count"),
        volume=("montant", "sum"),
    ).reset_index()
    top = par_compte.nlargest(NB_TOP_COMPTES, "operations")
    top["numero"] = masquer(top["numero"])
    print(top.to_string(index=False))


def alertes(surveillance):
    titre("5. Alertes")
    if len(surveillance) == 0:
        print("Aucun compte suspect.")
        return
    tableau = surveillance.copy()
    tableau["numero"] = masquer(tableau["numero"])
    print(tableau.to_string(index=False))


def exporter_alertes(df):
    chemin = DOSSIER + "/alertes.csv"
    colonnes = ["date", "numero", "titulaire", "type", "montant", "nb_alertes"] + REGLES
    transactions_alertes = df[df["nb_alertes"] > 0][colonnes]
    transactions_alertes.to_csv(chemin, index=False, encoding="utf-8")


def graphiques(df):
    frais_type = df.groupby("type")["frais"].sum().sort_values() / 1000
    graphique = frais_type.plot(
        kind="barh",
        figsize=(8, 3.5),
        title="Frais perçus par type d'opération",
        xlabel="Milliers de FCFA",
        ylabel="",
    )
    enregistrer(graphique, "frais_par_type.png")

    graphique = df.groupby("heure").size().plot(
        kind="bar",
        figsize=(10, 3.5),
        title="Nombre de transactions par heure",
        xlabel="Heure",
        ylabel="Transactions",
    )
    enregistrer(graphique, "transactions_par_heure.png")

    retraits = df[df["type"] == "retrait"]
    graphique = retraits.plot(
        kind="scatter", x="heure", y="montant",
        c=retraits["nb_alertes"].gt(0).map({True: "crimson", False: "steelblue"}),
        s=8, alpha=0.5, figsize=(10, 4),
        title="Retraits par heure — les alertes ressortent en rouge",
        xlabel="Heure", ylabel="Montant (FCFA)",
    )
    enregistrer(graphique, "alertes_retraits.png")


if __name__ == "__main__":
    df = charger_transactions(CHEMIN_CSV)
    df = application(df)
    surveillance = comptes_a_surveiller(df)

    print("=== PyMoney v2.0 ===")
    activite(df)
    revenus(df)
    usage(df)
    top_comptes(df)
    alertes(surveillance)

    os.makedirs(DOSSIER, exist_ok=True)
    exporter_alertes(df)
    graphiques(df)
    print()
    print("Rapport enregistré dans le dossier", DOSSIER)
