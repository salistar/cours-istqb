"""TP 4 : risques, estimation, ordre des tests et métriques. Solution."""
import csv
import sys
from pathlib import Path

DOSSIER = Path(__file__).resolve().parent


def lire(nom):
    with open(DOSSIER / nom, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def trois_points(a, m, b):
    """Renvoie l'estimation et l'écart, dans cet ordre."""
    return (a + 4 * m + b) / 6, (b - a) / 6


def taux_detection(avant, apres):
    """Part des défauts trouvés avant la livraison, en pourcentage."""
    return 100 * avant / (avant + apres)


def classer_risques(risques):
    """Renvoie des couples (id, niveau), du plus haut niveau au plus bas."""
    nombre = lambda texte: float(texte.replace(",", "."))
    niveaux = [(r["id"], nombre(r["probabilite"]) * nombre(r["impact"])) for r in risques]
    return sorted(niveaux, key=lambda n: -n[1])


def ordre_couverture(tests):
    """Couverture additionnelle : à chaque tour, le test qui ajoute le plus d'exigences."""
    reste = {t["id"]: set(t["exigences"].split()) for t in tests}
    couvert, ordre = set(), []
    while reste:
        meilleur = max(reste, key=lambda i: len(reste[i] - couvert))
        couvert |= reste.pop(meilleur)
        ordre.append(meilleur)
    return ordre


def ordre_priorite(tests):
    """Priorité d'abord (1 = haute), mais une dépendance passe toujours avant."""
    par_id = {t["id"]: t for t in tests}
    ordre = []

    def placer(test):
        if test["id"] in ordre:
            return
        if test["depend_de"]:
            placer(par_id[test["depend_de"]])
        ordre.append(test["id"])

    # À priorité égale, on joue d'abord le test qui ne dépend de rien.
    for test in sorted(tests, key=lambda t: (int(t["priorite"]), t["depend_de"] != "")):
        placer(test)
    return ordre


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
