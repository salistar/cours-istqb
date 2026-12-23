"""Petit outil pédagogique : couverture des instructions et des branches d'une fonction.

Usage : python couverture.py fichier.py fonction "(arguments du test 1)" "(arguments du test 2)" ...
Il comprend les affectations, if / else, for, while et return. Ce n'est pas un outil professionnel.
"""
import ast
import sys
from pathlib import Path

SORTIE = 0


def graphe(fonction):
    """Renvoie les instructions (numéros de ligne) et les branches (départ, arrivée)."""
    noeuds, branches = set(), set()

    def bloc(instructions, suite):
        for ins in reversed(instructions):
            ligne = ins.lineno
            noeuds.add(ligne)
            if isinstance(ins, ast.If):
                branches.add((ligne, bloc(ins.body, suite)))
                branches.add((ligne, bloc(ins.orelse, suite)))
            elif isinstance(ins, (ast.For, ast.While)):
                branches.add((ligne, bloc(ins.body, ligne)))
                branches.add((ligne, suite))
            elif not isinstance(ins, ast.Return) and suite != SORTIE:
                branches.add((ligne, suite))
            suite = ligne
        return suite

    corps = fonction.body
    if ast.get_docstring(fonction):
        corps = corps[1:]
    bloc(corps, SORTIE)
    return noeuds, branches


def executer(fonction, arguments):
    """Joue un test et note les lignes et les passages d'une ligne à l'autre."""
    lignes, passages, avant = set(), set(), [None]

    def espion(cadre, evenement, _):
        if cadre.f_code is not fonction.__code__:
            return None
        if evenement == "line":
            lignes.add(cadre.f_lineno)
            passages.add((avant[0], cadre.f_lineno))
            avant[0] = cadre.f_lineno
        elif evenement == "return":
            passages.add((avant[0], SORTIE))
        return espion

    sys.settrace(espion)
    try:
        resultat = fonction(*arguments)
    except Exception as erreur:
        resultat = f"ERREUR {type(erreur).__name__} : {erreur}"
    finally:
        sys.settrace(None)
    return resultat, lignes, passages


def main(fichier, nom, *tests):
    source = Path(fichier).read_text(encoding="utf-8")
    arbre = next(n for n in ast.parse(source).body
                 if isinstance(n, ast.FunctionDef) and n.name == nom)
    espace = {}
    exec(compile(source, fichier, "exec"), espace)
    noeuds, branches = graphe(arbre)
    vues, prises = set(), set()
    for texte in tests:
        arguments = ast.literal_eval(texte)
        resultat, lignes, passages = executer(espace[nom], arguments)
        vues |= lignes & noeuds
        prises |= passages & branches
        print(f"{nom}{texte} -> {resultat}")
    for titre, faits, tous in (("Instructions", vues, noeuds), ("Branches", prises, branches)):
        taux = 100 * len(faits) / len(tous) if tous else 100
        print(f"{titre:13}: {len(faits)}/{len(tous)} = {taux:.0f} %")
    for depart, arrivee in sorted(branches - prises):
        print(f"Branche jamais prise : ligne {depart} vers {arrivee or 'la sortie'}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
