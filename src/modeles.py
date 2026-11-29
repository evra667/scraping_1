from datetime import date
from pydantic import BaseModel, Field, ValidationError, field_validator


class Livre(BaseModel):
    chemin: str
    titre: str = Field(min_length=1)
    auteur: str = Field(min_length=1)
    isbn: str
    categorie: str
    prix: int = Field(gt=0)
    en_stock: bool
    note: int = Field(ge=1, le=5)
    jeton: str
    date_collecte: date

    @field_validator("isbn")
    @classmethod
    def isbn_valide(cls, valeur):
        chiffres = valeur.replace("-", "")
        if len(chiffres) != 13 or not chiffres.isdigit():
            raise ValueError("ISBN invalide")
        return valeur


if __name__ == "__main__":
    bon = {
        "chemin": "/livre/le-silence-du-wouri-1.html", "titre": "Le Silence du Wouri",
        "auteur": "Estelle Abena", "isbn": "978-2-3347-1815-4", "categorie": "Informatique",
        "prix": 20000, "en_stock": True, "note": 1, "jeton": "62bcea756fdf136b",
        "date_collecte": date.today(),
    }
    print(Livre(**bon))

    mauvais = dict(bon, prix=-5, isbn="abc")
    try:
        Livre(**mauvais)
    except ValidationError as erreur:
        print("Rejeté :", erreur.error_count(), "erreurs")
        for e in erreur.errors():
            print(" -", e["loc"][0], ":", e["msg"])