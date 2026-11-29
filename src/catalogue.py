from urllib.parse import urljoin
from bs4 import BeautifulSoup
import client

PREMIERE_PAGE = "/catalogue/page-1.html"
SEL_CARTES = "article.livre"
SEL_LIEN_TITRE = "h3 a"
SEL_NOTE = "p.note"
SEL_SUIVANT = "li.suivant a"


def lire_page(chemin):
    reponse = client.obtenir(chemin)
    soupe = BeautifulSoup(reponse.text, "lxml")
    meta = soupe.find("meta", attrs={"name": "wouri-controle"})
    livres = []
    for carte in soupe.select(SEL_CARTES):
        lien = carte.select_one(SEL_LIEN_TITRE)["href"]
        note = int(carte.select_one(SEL_NOTE)["aria-label"].split(" ")[0])
        livres.append({"lien": lien, "note": note})
    suivant = soupe.select_one(SEL_SUIVANT)
    chemin_suivant = urljoin(chemin, suivant["href"]) if suivant else None
    return {"chemin": chemin, "jeton": meta["content"],
            "livres": livres, "suivant": chemin_suivant}


def lister_pages():
    pages = []
    chemin = PREMIERE_PAGE
    while chemin:
        page = lire_page(chemin)
        pages.append(page)
        chemin = page["suivant"]
    return pages


if __name__ == "__main__":
    client.charger_robots()
    pages = lister_pages()
    total = sum(len(p["livres"]) for p in pages)
    print("Pages parcourues :", len(pages))
    print("Livres listés :", total)
    print("Premier livre :", pages[0]["livres"][0])
    print("Compteurs :", client.compteurs)