# Carnet de bord

## 29 novembre 2026
- Erreur : fiche.env sans effet. Cause : les variables doivent commencer par WOURI_. Correction : WOURI_MATRICULE, WOURI_MOT_DE_PASSE, WOURI_GRAINE.
- Erreur : .gitignore sans la ligne .env, corrigé avant le premier commit.
- Le dossier observatoire était dans Librairie_Wouri. Déplacé à côté, hors du dossier du site.
- Le robots.txt interdit /compte et /dsi/, que le sujet demande pourtant de collecter. Exception limitée à ces deux chemins, sur accord du professeur (à confirmer par écrit : source ____). /recherche reste interdite. Le délai, les 429 et le Retry-After restent respectés.