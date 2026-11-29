import json
from bs4 import BeautifulSoup
import client


def lire_fiche(chemin):
    reponse = client.obtenir(chemin)
    soupe = BeautifulSoup(reponse.text, "lxml")
    bloc = soupe.find("script", attrs={"type": "application/ld+json"})
    donnees = json.loads(bloc.string)
    meta = soupe.find("meta", attrs={"name": "wouri-controle"})
    return {
        "chemin": chemin,
        "titre": donnees["name"],
        "auteur": donnees["author"]["name"],
        "isbn": donnees["isbn"],
        "categorie": donnees["genre"],
        "prix": donnees["offers"]["price"],
        "en_stock": donnees["offers"]["availability"].endswith("InStock"),
        "jeton": meta["content"],
    }


if __name__ == "__main__":
    import catalogue
    client.charger_robots()
    page = catalogue.lire_page("/catalogue/page-1.html")
    premier = page["livres"][0]
    print(lire_fiche(premier["lien"]))
    print("Compteurs :", client.compteurs)