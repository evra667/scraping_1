from playwright.sync_api import sync_playwright
from config import MATRICULE, MOT_DE_PASSE, URL_SITE, USER_AGENT

SEL_CATEGORIE = "strong.categorie-suivie"
SEL_LIGNES_FACTURES = "table.factures tr"


def se_connecter_et_lire():
    compteurs = {"requetes": 0, "reponses_429": 0}

    with sync_playwright() as p:
        navigateur = p.chromium.launch()
        contexte = navigateur.new_context(user_agent=USER_AGENT)
        page = contexte.new_page()

        def compter_requete(requete):
            compteurs["requetes"] += 1

        def compter_reponse(reponse):
            if reponse.status == 429:
                compteurs["reponses_429"] += 1

        page.on("request", compter_requete)
        page.on("response", compter_reponse)

        page.goto(URL_SITE + "/connexion")
        page.fill("#matricule", MATRICULE)
        page.fill("#mot_de_passe", MOT_DE_PASSE)
        page.click("button[type=submit]")
        page.wait_for_url("**/compte")

        categorie = page.inner_text(SEL_CATEGORIE)
        factures = []
        for ligne in page.query_selector_all(SEL_LIGNES_FACTURES)[1:]:
            cellules = ligne.query_selector_all("td")
            lien = cellules[3].query_selector("a").get_attribute("href")
            factures.append({
                "numero": cellules[0].inner_text(),
                "date": cellules[1].inner_text(),
                "total": cellules[2].inner_text(),
                "lien_pdf": lien,
            })

        cookies = {c["name"]: c["value"] for c in contexte.cookies()}
        navigateur.close()
    return categorie, factures, compteurs, cookies


if __name__ == "__main__":
    categorie, factures, compteurs, _ = se_connecter_et_lire()
    print("Catégorie suivie :", categorie)
    print("Nombre de factures :", len(factures))
    for facture in factures[:3]:
        print(facture)
    print("Compteurs :", compteurs)