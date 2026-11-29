import time
import requests
from urllib import robotparser
from config import URL_SITE, USER_AGENT

session = requests.Session()
session.headers["User-Agent"] = USER_AGENT

compteurs = {"requetes": 0, "reponses_429": 0}
delai_minimum = 1.0
heure_derniere_requete = 0.0
regles_robots = None
CHEMINS_AUTORISES_PAR_LE_PROF = ["/compte", "/dsi/"]


def attendre():
    global heure_derniere_requete
    ecoule = time.time() - heure_derniere_requete
    if ecoule < delai_minimum:
        time.sleep(delai_minimum - ecoule)
    heure_derniere_requete = time.time()


def obtenir(chemin, verifier_robots=True):
    if verifier_robots and regles_robots is not None and not autorise(chemin):
        raise PermissionError(f"robots.txt interdit : {chemin}")
    url = URL_SITE + chemin
    for tentative in range(3):
        attendre()
        reponse = session.get(url, timeout=10)
        compteurs["requetes"] += 1
        if reponse.status_code != 429:
            return reponse
        compteurs["reponses_429"] += 1
        valeur = reponse.headers.get("Retry-After", "2")
        pause = int(valeur) if valeur.isdigit() else 2
        time.sleep(pause)
    raise RuntimeError(f"Toujours 429 pour {chemin}")


def charger_robots():
    global regles_robots, delai_minimum
    reponse = obtenir("/robots.txt", verifier_robots=False)
    regles = robotparser.RobotFileParser()
    regles.parse(reponse.text.splitlines())
    regles_robots = regles
    delai_demande = regles.crawl_delay("ObservatoireWouri")
    if delai_demande:
        delai_minimum = max(delai_minimum, float(delai_demande))


def autorise(chemin):
    for debut in CHEMINS_AUTORISES_PAR_LE_PROF:
        if chemin.startswith(debut):
            return True
    return regles_robots.can_fetch("ObservatoireWouri", URL_SITE + chemin)