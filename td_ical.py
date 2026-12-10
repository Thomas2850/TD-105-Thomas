"""
SAÉ 1.05 – TD « Extraire les données d'un emploi du temps iCalendar »
Fichier de départ à compléter : remplacez chaque « TODO ».

Nom, prénom :
Groupe :
"""
import csv
from collections import defaultdict
from datetime import datetime, timezone

FICHIER_ICS = "emploi.ics"
FICHIER_CSV = "cours.csv"


# ======================================================== Exercice 1 – Lire et découper
def lire_lignes(chemin):
    """Lit le fichier .ics et renvoie la liste de ses lignes.

    Étape 1a : renvoyez simplement les lignes du fichier.
    Étape 1b : recollez les lignes repliées. Une ligne qui commence par un
               espace est la suite de la ligne précédente (sans cet espace).
    """
    lignes = []
    with open(chemin, encoding="utf-8") as f:
        brutes = f.read().splitlines()
    for ligne in brutes:
        if ligne.startswith(" ") and len(lignes) > 0:
            lignes[-1] = lignes[-1] + ligne[1:]
        else:
            lignes.append(ligne)
    return lignes


def extraire_evenements(lignes):
    evenements = []
    courant = None
    for ligne in lignes:
        if ligne == "BEGIN:VEVENT":
            courant = {}
        elif ligne == "END:VEVENT":
            evenements.append(courant)
            courant = None
        elif courant is not None and ":" in ligne:
            cle, valeur = ligne.split(":", 1)
            courant[cle] = valeur
    return evenements
    


# ======================================================== Exercice 2 – Transformer
def nettoyer(texte):
    """Retire les échappements iCalendar : '\\,' devient ',' et '\\;' devient ';'."""
    # TODO 2a
    return texte


def vers_heure_locale(valeur):
    """Convertit '20261214T070000Z' (heure UTC) en datetime à l'heure de Paris."""
    # TODO 2b : 1) datetime.strptime(valeur, "%Y%m%dT%H%M%SZ")
    #           2) .replace(tzinfo=timezone.utc)  -> on précise que c'est de l'UTC
    #           3) .astimezone()                  -> conversion à l'heure de l'ordinateur
    return None


def transformer(ev):
    """Transforme un événement brut en dictionnaire « cours » propre."""
    # TODO 2c : complétez chaque valeur
    #  - code et intitule : coupez SUMMARY au premier espace (indice : .partition(" "))
    #  - date, debut, fin : utilisez vers_heure_locale puis .strftime("%d/%m/%Y") ou .strftime("%H:%M")
    #  - duree_h          : (fin - debut).total_seconds() / 3600
    #  - salle            : attention, LOCATION n'existe pas toujours ! (indice : ev.get(...))
    #  - groupes, enseignant : découpez DESCRIPTION sur "\\n", ignorez les morceaux vides
    #                          et celui qui commence par "(Export". L'enseignant est le dernier
    #                          morceau restant, les groupes sont tous les autres.
    return {
        "code": "",
        "intitule": "",
        "date": "",
        "debut": "",
        "fin": "",
        "duree_h": 0,
        "salle": "",
        "groupes": "",
        "enseignant": "",
    }


# ======================================================== Exercice 3 – Exporter
def exporter_csv(cours, chemin):
    """Écrit la liste des cours dans un fichier CSV lisible par Excel."""
    champs = ["code", "intitule", "date", "debut", "fin", "duree_h", "salle", "groupes", "enseignant"]
    # TODO 3 : ouvrez le fichier avec open(chemin, "w", newline="", encoding="utf-8-sig"),
    #          créez un csv.DictWriter(f, fieldnames=champs, delimiter=";"),
    #          écrivez l'en-tête (writeheader) puis une ligne par cours (writerow)
    pass


# ======================================================== Exercice 4 – Analyser
def heures_par_module(cours):
    """Renvoie {code_module: nombre_d_heures}."""
    totaux = defaultdict(float)
    # TODO 4a
    return dict(totaux)


def cours_du_groupe(cours, groupe):
    """Renvoie la liste des cours suivis par un groupe (ex. "RT1-TP A1")."""
    # TODO 4b
    return []


def heures_par_jour(cours):
    """Renvoie {date: nombre_d_heures}."""
    # TODO 4c
    return {}


# ======================================================== Programme principal
if __name__ == "__main__":
    lignes = lire_lignes(FICHIER_ICS)
    evenements = extraire_evenements(lignes)
    print(f"Ex.1 – {len(evenements)} événements trouvés")
    if evenements:
        print("       premier événement :", evenements[0])

    cours = [transformer(ev) for ev in evenements]
    if cours:
        print("Ex.2 – premier cours :", cours[0])

    exporter_csv(cours, FICHIER_CSV)
    print(f"Ex.3 – export terminé : ouvrez {FICHIER_CSV} dans Excel")

    print("Ex.4 – heures par module :", heures_par_module(cours))
    print("       cours du groupe RT1-TP A1 :", len(cours_du_groupe(cours, "RT1-TP A1")))
    print("       heures par jour :", heures_par_jour(cours))
