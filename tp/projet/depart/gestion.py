"""TP 4 : risques, estimation, ordre des tests et métriques. Remplace chaque « raise »."""
import csv
import sys
from pathlib import Path

DOSSIER = Path(__file__).resolve().parent


def lire(nom):
    with open(DOSSIER / nom, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def trois_points(a, m, b):
    """Renvoie l'estimation et l'écart, dans cet ordre."""
    raise NotImplementedError


def taux_detection(avant, apres):
    """Part des défauts trouvés avant la livraison, en pourcentage."""
    raise NotImplementedError


def classer_risques(risques):
    """Renvoie des couples (id, niveau), du plus haut niveau au plus bas."""
    raise NotImplementedError


def ordre_couverture(tests):
    """Couverture additionnelle : à chaque tour, le test qui ajoute le plus d'exigences."""
    raise NotImplementedError


def ordre_priorite(tests):
    """Priorité d'abord (1 = haute), mais une dépendance passe toujours avant."""
    raise NotImplementedError


def main():
    tests = lire("tests.csv")
    e, sd = trois_points(8, 14, 32)
    print(f"Estimation : {e:.0f} h, écart {sd:.0f} h")
    print(f"Taux de détection : {taux_detection(45, 5):.0f} %")
    for nom, niveau in classer_risques(lire("risques.csv")):
        print(f"Risque {nom} : niveau {niveau:g}")
    print("Ordre par couverture additionnelle :", ", ".join(ordre_couverture(tests)))
    print("Ordre par priorité et dépendances  :", ", ".join(ordre_priorite(tests)))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
