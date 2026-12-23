# TP 4. Risques, estimation, ordre des tests et métriques

**Modules** : 9 et 10. **Durée** : 75 minutes. **Outils** : un tableur, puis Python 3.9 ou plus.

Tous les chiffres sont inventés pour l'exercice. Tu fais d'abord les calculs dans le tableur, puis tu les programmes et des tests vérifient ton travail.

## Étape 1. Les risques dans le tableur

Ouvre `tp\projet\depart\risques.csv` dans ton tableur. Le séparateur est le point-virgule et la virgule sert aux décimales.

1. Ajoute une colonne `niveau` avec la formule `=C2*D2` et recopie-la vers le bas.
2. Trie du plus haut au plus bas.

**Lis le résultat** : R1 = 100, R4 = 80, R2 = 60, R3 = 1,8. Le risque le plus probable (R3) est le dernier.

## Étape 2. Les calculs sur papier

1. Trois points avec 8, 14 et 32 heures.
2. Taux de détection avec 45 défauts avant livraison et 5 après.
3. `tests.csv` : ordre par couverture additionnelle, puis ordre par priorité et dépendances (1 = la plus haute).

**Solution** : (8 + 56 + 32) / 6 = 16 et (32 - 8) / 6 = 4 ; 45 / 50 = 90 % ; T2, T3, T4 puis T1 et T5 ; T4, T5, T2, T1, T3.

## Étape 3. Programmer

Cette commande te place dans le dossier de départ, depuis la racine du cours.

```powershell
PS> cd tp\projet\depart
```

Elle n'affiche rien si tout va bien.

Cette commande lance les tests de contrôle avant ton travail.

```powershell
PS> python test_gestion.py
```

La dernière ligne est `FAILED (errors=5)` : les cinq fonctions sont vides. C'est le point de départ normal d'un travail guidé par les tests.

Ouvre `gestion.py` et complète une fonction à la fois. La première :

```python
def trois_points(a, m, b):
    """Renvoie l'estimation et l'écart, dans cet ordre."""
    return (a + 4 * m + b) / 6, (b - a) / 6
```

Cette commande relance seulement le test de cette fonction.

```powershell
PS> python test_gestion.py TestGestion.test_trois_points
```

`OK` veut dire que tu peux passer à la fonction suivante. Continue jusqu'à la cinquième.

**Indices**
- `classer_risques` : remplace la virgule décimale par un point avant `float`.
- `ordre_couverture` : garde un ensemble des exigences déjà couvertes et compte seulement les nouvelles.
- `ordre_priorite` : avant de placer un test, place celui dont il dépend.

## Étape 4. Lire le bilan

Cette commande affiche le bilan complet (ici avec la solution).

```powershell
PS> python gestion.py
Estimation : 16 h, écart 4 h
Taux de détection : 90 %
Risque R1 : niveau 100
Risque R4 : niveau 80
Risque R2 : niveau 60
Risque R3 : niveau 1.8
Ordre par couverture additionnelle : T2, T3, T4, T1, T5
Ordre par priorité et dépendances  : T4, T5, T2, T1, T3
```

Compare chaque ligne avec tes calculs. T1 et T5 n'ajoutent aucune exigence : leur ordre entre eux est libre.

## Étape 5. Écrire pour un décideur

Semaine 3 sur 4, 200 cas prévus, 120 exécutés, 102 réussis, 150 attendus à cette date, environnement arrêté deux jours, trois défauts bloquants sur le paiement. Écris cinq phrases.

**Une solution possible** : « Nous avons exécuté 60 % des cas, contre 75 % prévus. 85 % des cas exécutés réussissent. Le retard vient surtout de deux jours d'arrêt de l'environnement. Trois défauts bloquent encore le paiement, donc le critère de sortie n'est pas atteint. Je propose de décider jeudi : livrer si les corrections sont confirmées, sinon décaler d'une semaine. »

La solution du programme est dans `tp/projet/solution/gestion.py`.
