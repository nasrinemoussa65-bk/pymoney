HEURE_FIN_NUIT = 5
SEUIL_NUIT = 50000
FENETRE = "30min"
SEUIL_RAFALE = 3
FACTEUR = 10
MONTANT_MIN_ALERTE = 50000
REGLES = ["alerte_nuit", "alerte_rafale", "alerte_inhabituel"]

def regle_nuit(df):
    """ajoute la colonne alerte nuit"""
    heure=df["date"].dt.hour
    df["alerte_nuit"] = (df["heure"] < HEURE_FIN_NUIT) & (df["montant"] >= SEUIL_NUIT)
    return df 
    
def regle_inhabituel(df):
    df["mediane_compte"] = df.groupby("numero")["montant"].transform("median")
    df["alerte_inhabituel"] = (df["montant"] > FACTEUR * df["mediane_compte"]) & (df["montant"] >= MONTANT_MIN_ALERTE)
    return df 

def rafales(df):
    df["nb_fenetre"] = (
    df.groupby("numero")
      .rolling(FENETRE, on="date")["montant"]
      .count()
      .values
)
    df["alerte_rafale"] = df["nb_fenetre"] >= SEUIL_RAFALE
    return df

def application(df):
    df=regle_nuit(df)
    df=regle_inhabituel(df)
    df=rafales(df)
    
    df["nb_alertes"]=df[REGLES].sum(axis=1)
    return df

def comptes_a_surveiller(df):
    df=application(df)
    surveillance = (
    df.groupby(["numero", "titulaire"])
      .agg(operations=("montant", "count"),
           alertes=("nb_alertes", "sum"),
           nuit=("alerte_nuit", "sum"),
           rafale=("alerte_rafale", "sum"),
           inhabituel=("alerte_inhabituel", "sum"))
      .reset_index()
)
    surveillance = surveillance[surveillance["alertes"] > 0]
    
    return surveillance.sort_values("alertes", ascending=False)
    