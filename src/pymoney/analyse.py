import pandas as pd
import numpy as np
import os
from stockage import exporter_csv

def charger_transactions(chemin):
    df = pd.read_csv(chemin)

    df = df.drop_duplicates()

    df["montant"] = pd.to_numeric(df["montant"].astype(str).str.replace(" ", ""), errors="coerce")
    df = df[df["montant"] >= 100].copy()
    
    df["type"] = df["type"].str.strip().str.lower()
    frais_retrait = pd.cut(
        df["montant"],
        bins=[0, 5000, 20000, 100000, float("inf")],
        labels=[50, 150, 400, 1000],
    ).astype(int)
    attendus = frais_retrait.where(df["type"] == "retrait", 0)
    attendus = (df["montant"] // 100).where(df["type"] == "transfert", attendus)
    df["frais"] = df["frais"].fillna(attendus)
    
    df["date"] = pd.to_datetime(df["date"])
    df["montant"] = df["montant"].astype(int)
    df["frais"] = df["frais"].astype(int)
    df = df.sort_values("date").reset_index(drop=True)
    return df
    
def statistiques_globales(df) :
    return({"Nombre d'opérations": df.rows, "Volume": df["montant"].sum, "Frais totaux": df["frais"].sum, "Montant médian": np.median(df["montant"]), "Heure de pointe": ""})


def statistiques_compte(df, numero):
    informations = {"user": "", "depot": "", "retrait": "", "transfert": ""}
    df_user = (df["numero"] == numero)
    informations["user"] = statistiques_globales(df_user)
    
    df_depot = (df["type"] == "depot")
    informations["depot"] = statistiques_globales(df_depot)
    df_retrait = (df["type"] == "retrait")
    informations["retrait"] = statistiques_globales(df_retrait)
    df_transfert = (df["type"] == "transfert")
    informations["transfert"] = statistiques_globales(df_transfert)
    return informations
    
def graphiques(df, dossier="graphiques"):
    os.makedirs(dossier, exist_ok=True)
    
    par_jour = df.groupby("jour")["montant"].sum() / 1_000_000
    graphique1 = par_jour.plot(
        figsize=(10, 4),
        title="Volume quotidien des transactions (millions de FCFA)",
        xlabel="",
        ylabel="Millions de FCFA",
    );
    graphique1.get_figure().savefig(dossier + "/montant_par_jour.png", dpi=150, bbox_inches="tight")
    
    frais_type = df.groupby("type")["frais"].sum().sort_values()
    graphique2 = frais_type.plot(
        kind="barh",
        figsize=(8, 3.5),
        title="Frais perçus par type d'opération",
        xlabel="FCFA",
    );
    graphique2.get_figure().savefig(dossier + "/frais_par_type.png", dpi=150, bbox_inches="tight")
    
    graphique3 = df["montant"].plot(
        kind="hist",
        bins=50,
        figsize=(8, 4),
        title="Distribution des montants",
        xlabel="Montant (FCFA)",
    );
    graphique3.get_figure().savefig(dossier + "/montant.png", dpi=150, bbox_inches="tight")
    
    return dossier

def statistiques(comptes, user):
    exporter_csv(comptes, "comptes.csv")
    df = charger_transactions("comptes.csv")
    statistiques_globales(df)
    statistiques_compte(df, user)
    
    
    