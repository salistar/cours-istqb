# TP 2. Transitions d'état

**Modules** : 6 et 10. **Durée** : 45 minutes. **Outil** : Python 3.9 ou plus.

Le fichier `note_frais.py` décrit une note de frais. Il contient **un défaut caché exprès**.

## Le modèle attendu

| État | soumettre | approuver | rejeter | corriger |
|---|---|---|---|---|
| Brouillon | Soumise | | | |
| Soumise | | Approuvée | Rejetée | |
| Rejetée | | | | Brouillon |
| Approuvée | | | | |

Une case vide est une transition interdite : le programme doit lever `TransitionInterdite` et ne pas changer d'état.

## Étape 1. Compter avant de coder

Réponds sur papier : combien d'états, de transitions valides, de cases, de transitions interdites ?

**Solution** : 4 états, 4 transitions valides, 16 cases, 12 interdites.

## Étape 2. Mesurer le test fourni

Cette commande te place dans le dossier de départ, depuis la racine du cours.

```powershell
PS> cd tp\projet\depart
```

Elle n'affiche rien si tout va bien.

Cette commande joue le test fourni, qui fait « soumettre, approuver ».

```powershell
PS> python test_note_frais.py
.
----------------------------------------------------------------------
Ran 1 test in 0.000s

OK
```

Le test passe, mais il ne couvre que 3 états sur 4 (75 %), 2 transitions valides sur 4 (50 %) et 2 cases sur 16 (12,5 %).

## Étape 3. Couvrir les quatre transitions valides en un test

Remplace la liste `parcours` par un trajet qui prend les quatre flèches :

```python
        parcours = [
            ("soumettre", "Soumise"), ("rejeter", "Rejetée"), ("corriger", "Brouillon"),
            ("soumettre", "Soumise"), ("approuver", "Approuvée"),
        ]
```

Cette commande rejoue le test complété.

```powershell
PS> python test_note_frais.py
```

Tu dois encore lire `OK` : le parcours normal est juste. Le défaut n'est pas là.

## Étape 4. Tenter les douze transitions interdites

Ajoute avant les deux dernières lignes :

```python
CHEMINS = {
    "Brouillon": [],
    "Soumise": ["soumettre"],
    "Rejetée": ["soumettre", "rejeter"],
    "Approuvée": ["soumettre", "approuver"],
}
VALIDES = {("Brouillon", "soumettre"), ("Soumise", "approuver"),
           ("Soumise", "rejeter"), ("Rejetée", "corriger")}
EVENEMENTS = ["soumettre", "approuver", "rejeter", "corriger"]


class TestTransitionsInvalides(unittest.TestCase):
    def test_les_douze_cases_vides(self):
        for etat, chemin in CHEMINS.items():
            for evenement in EVENEMENTS:
                if (etat, evenement) in VALIDES:
                    continue
                with self.subTest(etat=etat, evenement=evenement):
                    note = NoteFrais()
                    for pas in chemin:
                        getattr(note, pas)()
                    with self.assertRaises(TransitionInterdite):
                        getattr(note, evenement)()
                    self.assertEqual(note.etat, etat)
```

`CHEMINS` amène une note neuve dans chaque état. Chaque passage ne tente qu'**une** transition interdite, pour éviter qu'un défaut en masque un autre.

Cette commande joue seulement les transitions interdites.

```powershell
PS> python test_note_frais.py TestTransitionsInvalides
F
======================================================================
FAIL: test_les_douze_cases_vides (...) (etat='Rejetée', evenement='approuver')
----------------------------------------------------------------------
[...]
AssertionError: TransitionInterdite not raised
[...]
FAILED (failures=1)
```

La ligne `FAIL` donne l'état et l'événement : une note rejetée peut être approuvée. `not raised` veut dire que le refus attendu n'est pas venu.

## Étape 5. Corriger, confirmer, vérifier la régression

Dans `note_frais.py`, la méthode `approuver` accepte `["Soumise", "Rejetée"]`. Garde seulement `["Soumise"]`.

Cette commande rejoue toute la suite.

```powershell
PS> python test_note_frais.py
..
----------------------------------------------------------------------
Ran 2 tests in 0.000s

OK
```

Deux points et `OK`. Les 16 cases sont maintenant exercées : 100 % de « toutes les transitions ».

## Exercice

Ajoute un état « Annulée », atteint depuis Brouillon par l'événement `annuler`. Combien de cases et de transitions interdites ?

**Solution** : 5 états × 5 événements = 25 cases, 5 valides, donc 20 interdites.
