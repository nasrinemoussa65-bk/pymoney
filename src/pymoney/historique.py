from datetime import datetime

def historique(user):
    print("---- Historique du compte ----")
    i = 0
    sum_frais = 0
    while i < len(user["historique"]):
        print(i + 1, ". ", user["historique"][i]["type"], end=" ")
        print(user["historique"][i]["montant"], "FCFA", end=" ")
        print("frais: ", user["historique"][i]["frais"], "FCFA", end=" ")
        day = datetime.fromisoformat(user["historique"][i]["date"])
        print("date:", day.strftime("%Y-%m-%d %H:%M"))
        sum_frais += user["historique"][i]["frais"]
        i += 1
    print("Total des frais : ", sum_frais, "FCFA")
            