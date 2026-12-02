# PyMoney

Application de Mobile Money en console, avec analyse des transactions et détection de fraude.

## Lancement

```bash
uv sync
uv run main.py
```

Pour l'analyse et le rapport, placer le fichier `transactions.csv` à la racine du projet, puis :

```bash
uv run analyse.py
uv run rapport.py
```

## Fonctionnalités

- Connexion avec un numéro de compte
- Solde, dépôt, retrait, transfert et historique
- Frais de retrait selon la grille, frais de transfert de 1 %
- Plafond journalier de 1 000 000 FCFA de sorties
- Sauvegarde automatique des comptes dans `comptes.json`, fichier corrompu renommé en `.bak`
- Saisies robustes : une saisie invalide ne fait pas planter le programme
- Export de toutes les transactions dans `demo_export.csv` (menu 6)
- Statistiques du compte connecté (menu 8)
- `generateur.py` : 20 transactions aléatoires sur 30 jours pour les tests
- `analyse.py` : nettoyage du CSV, statistiques globales et graphiques dans `graphiques/`
- `fraude.py` : trois règles de détection (nuit, rafale, montant inhabituel) et classement des comptes à surveiller
- `rapport.py` : rapport opérateur en 5 sections, `rapport/alertes.csv` et graphiques dans `rapport/`

## Modules

| Fichier | Rôle |
|---------|------|
| `main.py` | Connexion au compte |
| `operations.py` | Menu et saisie des montants |
| `config.py` | Règles métier : montant minimum, plafonds, grille de frais |
| `depot.py`, `retrait.py`, `transfert.py` | Les opérations |
| `historique.py` | Affichage de l'historique |
| `sorties_du_jour.py` | Total des sorties du jour pour le plafond |
| `donnees.py` | Comptes de départ |
| `stockage.py` | Sauvegarde JSON et export CSV |
| `generateur.py` | Fausses transactions pour les tests |
| `analyse.py` | Analyse des transactions avec Pandas |
| `fraude.py` | Règles de détection de fraude |
| `rapport.py` | Rapport opérateur |

## Répartition du travail

À compléter.
