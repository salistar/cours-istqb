# TP 1. Partitions, valeurs limites et table de décision

**Modules** : 5 et 6. **Durée** : 60 minutes. **Outil** : Python 3.9 ou plus, sans rien installer d'autre.

Le fichier `regles.py` contient deux règles métier et **deux défauts cachés exprès**. Ne le lis pas tout de suite : tu dois trouver les défauts avec tes tests, comme en boîte noire.

## La spécification

**Tarif du musée** (âge entier) : moins de 12 ans gratuit, 12 à 17 ans demi-tarif, 18 à 64 ans plein tarif, 65 ans et plus tarif senior. Un âge négatif est refusé par une erreur `ValueError`.

**Location de voiture** : 21 ans au moins. Permis de 2 ans ou plus : `accord`. Permis plus récent : `accord avec supplément` si le client prend l'assurance complète, sinon `refus`.

## Étape 1. Préparer

Cette commande te place dans le dossier de départ.

```powershell
PS> cd tp\projet\depart
```

Elle n'affiche rien : c'est normal. Le chemin de l'invite a changé.

Cette commande vérifie que Python répond.

```powershell
PS> python --version
```

Lis le numéro affiché : il doit être 3.9 ou plus. Si la commande est inconnue, installe Python depuis son site officiel.

## Étape 2. Lancer les tests par partitions

Sur papier, écris les cinq partitions de l'âge et une valeur au milieu de chacune. Puis compare avec la classe `TestPartitions` de `test_regles.py`.

Cette commande joue les deux tests fournis.

```powershell
PS> python test_regles.py
..
----------------------------------------------------------------------
Ran 2 tests in 0.000s

OK
```

Un point veut dire « un test réussi ». `OK` veut dire que tout passe. La couverture des partitions est de 5 sur 5, et pourtant un défaut est présent. La durée affichée peut changer.

## Étape 3. Ajouter les valeurs limites

Sur papier, liste les limites à deux valeurs : -1, 0, 11, 12, 17, 18, 64 et 65. Écris le résultat attendu de chacune **à partir de la spécification**, jamais à partir du code. Ajoute ensuite cette classe dans `test_regles.py`, avant les deux dernières lignes :

```python
class TestLimites(unittest.TestCase):
    def test_deux_valeurs(self):
        cas = [(0, "gratuit"), (11, "gratuit"), (12, "demi"), (17, "demi"),
               (18, "plein"), (64, "plein"), (65, "senior")]
        for age, attendu in cas:
            with self.subTest(age=age):
                self.assertEqual(tarif_musee(age), attendu)

    def test_moins_un(self):
        with self.assertRaises(ValueError):
            tarif_musee(-1)
```

`subTest` continue la boucle même après un échec et affiche la valeur fautive.

Cette commande joue seulement la nouvelle classe.

```powershell
PS> python test_regles.py TestLimites
F.
======================================================================
FAIL: test_deux_valeurs (__main__.TestLimites.test_deux_valeurs) (age=12)
----------------------------------------------------------------------
[...]
AssertionError: 'gratuit' != 'demi'
- gratuit
+ demi
[...]
FAILED (failures=1)
```

Lis d'abord la ligne `FAIL` : l'âge fautif est 12. Dans `AssertionError`, la première valeur est l'obtenu, la seconde l'attendu. Les lignes `[...]` remplacent des détails techniques.

## Étape 4. Table de décision

Sur papier, écris les huit règles de la location, puis réduis la table à quatre règles. Vérifie que 2 + 1 + 1 + 4 = 8.

Ajoute la classe `TestDecision` (elle est dans `..\solution\test_regles.py`), ou écris la tienne avec les huit combinaisons.

Cette commande joue les huit règles.

```powershell
PS> python test_regles.py TestDecision
```

Deux échecs apparaissent, pour `age=19, permis=2, assurance=True` et `age=19, permis=1, assurance=True`. Un client trop jeune est accepté dès qu'il prend l'assurance.

**Question** : la table réduite avec un seul client de 19 ans **sans** assurance aurait-elle trouvé ce défaut ? Non. La table dit que l'assurance est sans effet, mais le code en tient compte. Sur une règle risquée, joue plusieurs valeurs derrière chaque tiret.

## Étape 5. Corriger et confirmer

Ouvre `regles.py` et corrige :
- `if age <= 12:` devient `if age < 12:` ;
- `if age < 21 and not assurance:` devient `if age < 21:`.

Cette commande rejoue tout : la confirmation (les tests qui échouaient) et la régression (les autres).

```powershell
PS> python test_regles.py
.....
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
```

Cinq points et `OK` : les deux défauts sont corrigés et rien d'autre n'a cassé.

## Pour aller plus loin

1. Écris les limites à **trois** valeurs pour 12 ans. Réponse : bornes 11 et 12, donc 10, 11, 12 et 13.
2. Rédige le rapport de défaut de l'âge de 12 ans avec un titre, des étapes, l'attendu, l'obtenu, une sévérité et une priorité.

La solution complète est dans `tp/projet/solution/`.
