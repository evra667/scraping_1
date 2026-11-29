import re
from pathlib import Path
import pdfplumber
import client
from espace_client import se_connecter_et_lire

DOSSIER_PDF = Path(__file__).parent.parent / "donnees" / "factures"


def en_nombre(texte):
    chiffres = "".join(c for c in texte if c.isdigit())
    return int(chiffres)


def telecharger(factures, cookies):
    DOSSIER_PDF.mkdir(parents=True, exist_ok=True)
    client.session.cookies.update(cookies)
    for facture in factures:
        reponse = client.obtenir(facture["lien_pdf"])
        if "pdf" not in reponse.headers.get("Content-Type", ""):
            raise RuntimeError("Ce n'est pas un PDF : " + facture["lien_pdf"])
        fichier = DOSSIER_PDF / (facture["numero"] + ".pdf")
        fichier.write_bytes(reponse.content)
        facture["fichier"] = str(fichier)


def extraire(fichier):
    texte = ""
    lignes = []
    with pdfplumber.open(fichier) as pdf:
        for page in pdf.pages:
            texte += (page.extract_text() or "") + "\n"
            for tableau in page.extract_tables():
                for rangee in tableau:
                    if rangee[0] == "ISBN":
                        continue
                    lignes.append({
                        "isbn": rangee[0],
                        "titre": rangee[1],
                        "quantite": en_nombre(rangee[2]),
                        "prix_unitaire": en_nombre(rangee[3]),
                        "total": en_nombre(rangee[4]),
                    })
    total_affiche = en_nombre(re.search(r"Total TTC\s*:\s*([^\n]+)", texte).group(1))
    jeton = re.search(r"Contr.le\s*:\s*([0-9a-f]+)", texte).group(1)
    return {"lignes": lignes, "total_affiche": total_affiche, "jeton": jeton}


if __name__ == "__main__":
    client.charger_robots()
    categorie, factures, compteurs_playwright, cookies = se_connecter_et_lire()
    telecharger(factures, cookies)
    for facture in factures:
        facture.update(extraire(facture["fichier"]))
        somme = sum(ligne["total"] for ligne in facture["lignes"])
        print(facture["numero"], "| lignes :", len(facture["lignes"]),
              "| somme des lignes :", somme, "| total affiché :", facture["total_affiche"])
    print("Compteurs client :", client.compteurs)
    print("Compteurs Playwright :", compteurs_playwright)