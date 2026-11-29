from bs4 import BeautifulSoup
import client

client.charger_robots()
reponse = client.obtenir("/catalogue/page-1.html")
soupe = BeautifulSoup(reponse.text, "lxml")

cartes = soupe.select("article.livre")
print("Livres sur la page :", len(cartes))

for carte in cartes[:3]:
    titre = carte.select_one("h3 a").get_text(strip=True)
    auteur = carte.select_one("p.auteur").get_text(strip=True)
    prix = carte.select_one("p.prix").get_text(strip=True)
    print(titre, "|", auteur, "|", prix)

meta = soupe.find("meta", attrs={"name": "wouri-controle"})
print("Jeton :", meta["content"])
print("Matricule vu par le site :", meta["data-matricule"])
print("Compteurs :", client.compteurs)