import sqlite3
from base import BASE


def statistiques(categorie):
    connexion = sqlite3.connect(BASE)
    titres, prix_moyen = connexion.execute(
        "SELECT COUNT(*), ROUND(AVG(prix), 2) FROM livres WHERE categorie = ?",
        (categorie,)).fetchone()
    ruptures = connexion.execute(
        "SELECT COUNT(*) FROM livres WHERE categorie = ? AND en_stock = 0",
        (categorie,)).fetchone()[0]
    top3 = connexion.execute(
        "SELECT titre, note, prix FROM livres WHERE categorie = ? "
        "ORDER BY note DESC, prix ASC, titre ASC LIMIT 3",
        (categorie,)).fetchall()
    connexion.close()
    return {"categorie": categorie, "titres": titres, "prix_moyen": prix_moyen,
            "ruptures": ruptures, "top3": top3}


if __name__ == "__main__":
    print(statistiques("Poésie"))