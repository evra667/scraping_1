from pathlib import Path
import os
from dotenv import load_dotenv

RACINE = Path(__file__).parent.parent
load_dotenv(RACINE / ".env")

MATRICULE = os.getenv("MATRICULE")
MOT_DE_PASSE = os.getenv("MOT_DE_PASSE")
COURRIEL = os.getenv("COURRIEL")
URL_SITE = os.getenv("URL_SITE", "http://127.0.0.1:8000")

USER_AGENT = f"ObservatoireWouri/1.0 (+{MATRICULE}; {COURRIEL})"

if __name__ == "__main__":
    print("User-Agent :", USER_AGENT)
    print("URL du site :", URL_SITE)
    print("Mot de passe présent :", MOT_DE_PASSE is not None)