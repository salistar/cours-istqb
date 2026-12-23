"""Règles métier du TP 1. Deux défauts sont cachés exprès dans ce fichier."""


def tarif_musee(age):
    """Moins de 12 ans : gratuit. 12 à 17 : demi. 18 à 64 : plein. 65 et plus : senior."""
    if age < 0:
        raise ValueError("âge négatif")
    if age <= 12:
        return "gratuit"
    if age <= 17:
        return "demi"
    if age <= 64:
        return "plein"
    return "senior"


def louer_voiture(age, annees_permis, assurance):
    """21 ans au moins. Moins de 2 ans de permis : assurance complète obligatoire, avec supplément."""
    if age < 21 and not assurance:
        return "refus"
    if annees_permis >= 2:
        return "accord"
    if assurance:
        return "accord avec supplément"
    return "refus"
