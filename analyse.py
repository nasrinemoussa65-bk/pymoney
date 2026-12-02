import os

import matplotlib.pyplot as plt
import pandas as pd

from stockage import exporter_csv

TYPES_VALIDES = {"depot", "retrait", "transfert", "paiement"}
GRILLE_BORNES = [0, 5000, 20000, 100000, float("inf")]
GRILLE_FRAIS = [50, 150, 400, 1000]

CHEMIN_CSV = "transactions.csv"
CHEMIN_EXPORT = "demo_export.csv"


def charger_transactions(chemin):
    """Charge et nettoie un export CSV de PyMoney."""
    df = pd.read_csv(chemin, dtype={"numero": str, "contrepartie": str})

    df = df.drop_duplicates()

    df["type"] = df["type"].str.strip().str.lower()
    df = df[df["type"].isin(TYPES_VALIDES)]

    df["montant"] = pd.to_numeric(df["montant"].astype(str).str.replace(" ", ""), errors="coerce")
    df = df[df["montant"] >= 100].copy()

    frais_retrait = pd.cut(
        df["montant"],
        bins=GRILLE_BORNES,
        labels=GRILLE_FRAIS,
    ).astype(int)
    attendus = frais_retrait.where(df["type"] == "retrait", 0)
    attendus = (df["montant"] // 100).where(df["type"] == "transfert", attendus)
    df["frais"] = df["frais"].fillna(attendus)

    annuaire = df.dropna(subset=["titulaire"]).drop_duplicates("numero").set_index("numero")["titulaire"]
    df["titulaire"] = df["titulaire"].fillna(df["numero"].map(annuaire))

    df["date"] = pd.to_datetime(df["date"])
    df["montant"] = df["montant"].astype(int)
    df["frais"] = df["frais"].astype(int)
    df["jour"] = df["date"].dt.date
    df["heure"] = df["date"].dt.hour

    return df.sort_values(["numero", "date"]).reset_index(drop=True)


def statistiques_globales(df):
    """Indicateurs clés de toute l'activité."""
    return {
        "Nombre d'opérations": len(df),
        "Volume": int(df["montant"].sum()),
        "Frais totaux": int(df["frais"].sum()),
        "Montant médian": int(df["montant"].median()),
        "Heure de pointe": int(df["heure"].value_counts().idxmax()),
    }


def statistiques_compte(df, numero):
    """Indicateurs clés d'un compte. Lève une ValueError si le compte n'a aucune transaction."""
    df_user = df[df["numero"] == numero]
    if len(df_user) == 0:
        raise ValueError(f"Le compte {numero} n'a aucune transaction")

    informations = statistiques_globales(df_user)
    informations["Répartition par type"] = df_user["type"].value_counts().to_dict()
    return informations


def afficher_statistiques(stats):
    for cle, valeur in stats.items():
        print(f"{cle:<22}: {valeur}")


def graphiques(df, dossier="graphiques"):
    """Enregistre les graphiques d'analyse en PNG. Renvoie la liste des chemins."""
    os.makedirs(dossier, exist_ok=True)
    fichiers = []

    par_jour = df.groupby("jour")["montant"].sum() / 1_000_000
    graphique1 = par_jour.plot(
        figsize=(10, 4),
        title="Volume quotidien des transactions (millions de FCFA)",
        xlabel="",
        ylabel="Millions de FCFA",
    )
    chemin = os.path.join(dossier, "montant_par_jour.png")
    graphique1.get_figure().savefig(chemin, dpi=150, bbox_inches="tight")
    plt.close(graphique1.get_figure())
    fichiers.append(chemin)

    frais_type = df.groupby("type")["frais"].sum().sort_values()
    graphique2 = frais_type.plot(
        kind="barh",
        figsize=(8, 3.5),
        title="Frais perçus par type d'opération",
        xlabel="FCFA",
    )
    chemin = os.path.join(dossier, "frais_par_type.png")
    graphique2.get_figure().savefig(chemin, dpi=150, bbox_inches="tight")
    plt.close(graphique2.get_figure())
    fichiers.append(chemin)

    graphique3 = df["montant"].plot(
        kind="hist",
        bins=50,
        figsize=(8, 4),
        title="Distribution des montants",
        xlabel="Montant (FCFA)",
    )
    chemin = os.path.join(dossier, "montant.png")
    graphique3.get_figure().savefig(chemin, dpi=150, bbox_inches="tight")
    plt.close(graphique3.get_figure())
    fichiers.append(chemin)

    return fichiers


def statistiques(comptes, user):
    exporter_csv(comptes, CHEMIN_EXPORT)
    df = charger_transactions(CHEMIN_EXPORT)
    try:
        informations = statistiques_compte(df, user)
    except ValueError as e:
        print(f" {e}")
        return
    print("=== Mes statistiques ===")
    afficher_statistiques(informations)


if __name__ == "__main__":
    df = charger_transactions(CHEMIN_CSV)

    print("=== Statistiques globales ===")
    afficher_statistiques(statistiques_globales(df))

    fichiers = graphiques(df)
    print()
    print(f"{len(fichiers)} graphiques enregistrés :")
    for fichier in fichiers:
        print(f"   {fichier}")
