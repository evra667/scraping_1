import json
import sqlite3
from pathlib import Path

DOSSIER = Path(__file__).parent.parent / "donnees"
BASE = DOSSIER / "observatoire.db"


def ouvrir_base():
    connexion = sqlite3.connect(BASE)
    connexion.execute("""
        CREATE TABLE IF NOT EXISTS livres (
            chemin TEXT PRIMARY KEY, isbn TEXT, titre TEXT, auteur TEXT,
            categorie TEXT, prix INTEGER, en_stock INTEGER, note INTEGER,
            jeton TEXT, date_collecte TEXT)""")
    connexion.execute("""
        CREATE TABLE IF NOT EXISTS controles (
            chemin TEXT, jeton TEXT, jour TEXT)""")
    return connexion


def enregistrer(connexion, livres, controles):
    connexion.execute("DELETE FROM livres")
    connexion.execute("DELETE FROM controles")
    for livre in livres:
        connexion.execute("""
            INSERT INTO livres (chemin, isbn, titre, auteur, categorie, prix,
                                en_stock, note, jeton, date_collecte)
            VALUES (:chemin, :isbn, :titre, :auteur, :categorie, :prix,
                    :en_stock, :note, :jeton, :date_collecte)""", livre)
    for controle in controles:
        connexion.execute("""
            INSERT INTO controles (chemin, jeton, jour)
            VALUES (:chemin, :jeton, :jour)""", controle)
    connexion.commit()


def lire_jsonl(nom_fichier):
    with open(DOSSIER / nom_fichier, encoding="utf-8") as f:
        return [json.loads(ligne) for ligne in f]


if __name__ == "__main__":
    connexion = ouvrir_base()
    enregistrer(connexion, lire_jsonl("livres.jsonl"), lire_jsonl("controles.jsonl"))
    for table in ["livres", "controles"]:
        n = connexion.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        print(table, ":", n, "lignes")
    connexion.close()