import json
from datetime import date
from pathlib import Path
from pydantic import ValidationError
import client
import catalogue
import fiche
from modeles import Livre

DOSSIER = Path(__file__).parent.parent / "donnees"


def ajouter(nom_fichier, objet):
    with open(DOSSIER / nom_fichier, "a", encoding="utf-8") as f:
        f.write(json.dumps(objet, ensure_ascii=False) + "\n")


def collecter():
    DOSSIER.mkdir(exist_ok=True)
    for nom in ["livres.jsonl", "rejets.jsonl", "controles.jsonl"]:
        (DOSSIER / nom).write_text("")

    jour = date.today()
    client.charger_robots()
    pages = catalogue.lister_pages()
    for page in pages:
        ajouter("controles.jsonl", {"chemin": page["chemin"], "jeton": page["jeton"], "jour": str(jour)})

    valides = 0
    rejets = 0
    for page in pages:
        for entree in page["livres"]:
            try:
                donnees = fiche.lire_fiche(entree["lien"])
                livre = Livre(**donnees, note=entree["note"], date_collecte=jour)
            except ValidationError as erreur:
                rejets += 1
                raisons = [f"{e['loc'][0]} : {e['msg']}" for e in erreur.errors()]
                ajouter("rejets.jsonl", {"lien": entree["lien"], "raisons": raisons})
                continue
            except Exception as erreur:
                rejets += 1
                ajouter("rejets.jsonl", {"lien": entree["lien"], "raisons": [str(erreur)]})
                continue
            ajouter("livres.jsonl", livre.model_dump(mode="json"))
            ajouter("controles.jsonl", {"chemin": livre.chemin, "jeton": livre.jeton, "jour": str(jour)})
            valides += 1
            if (valides + rejets) % 50 == 0:
                print(valides + rejets, "fiches traitées...")

    print("Livres valides :", valides)
    print("Rejets :", rejets)
    print("Compteurs :", client.compteurs)


if __name__ == "__main__":
    collecter()