"""Fonctions mesurées dans le TP 3."""


def a_payer(montant, premium):
    prix = montant
    if premium:
        prix = montant * 0.9
    if montant > 500:
        port = 0
    else:
        port = 30
    return prix + port


def total(prix):
    somme = 0
    for p in prix:
        if p > 0:
            somme += p
    return somme


def part(montant, personnes):
    return montant / personnes
