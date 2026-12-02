from datetime import datetime

def sorties_du_jour(user):
    sum_sorties = 0
    today = datetime.now()
    for i in range(len(user["historique"])):
        day = datetime.fromisoformat(user["historique"][i]["date"])
        if day.date() == today.date() and user["historique"][i]["type"] != "depot":
            sum_sorties += user["historique"][i]["montant"]
    return sum_sorties
