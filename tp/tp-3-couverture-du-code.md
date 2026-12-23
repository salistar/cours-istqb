# TP 3. Couverture des instructions et des branches

**Module** : 7. **Durée** : 45 minutes. **Outil** : Python 3.9 ou plus.

`couverture.py` est un petit outil **pédagogique** écrit pour ce cours. Il comprend les affectations, `if`, `else`, `for`, `while` et `return`. En entreprise, on utilise un outil reconnu comme coverage.py ou JaCoCo.

## Étape 1. Dessiner

Ouvre `prix.py` et dessine le graphe de la fonction `a_payer`. Compte les instructions et les branches.

**Solution** : 7 instructions, 8 branches (4 conditionnelles et 4 inconditionnelles). Le mot `else` n'est pas une instruction.

## Étape 2. Un seul test

Prévois d'abord sur papier la couverture d'un client premium à 600 dirhams.

Cette commande te place dans le dossier de départ, depuis la racine du cours.

```powershell
PS> cd tp\projet\depart
```

Elle n'affiche rien si tout va bien.

Cette commande joue un test et mesure. Garde les guillemets autour des parenthèses.

```powershell
PS> python couverture.py prix.py a_payer "(600, True)"
a_payer(600, True) -> 540.0
Instructions : 6/7 = 86 %
Branches     : 5/8 = 62 %
Branche jamais prise : ligne 6 vers 8
Branche jamais prise : ligne 8 vers 11
Branche jamais prise : ligne 11 vers 12
```

Les numéros sont ceux des lignes du fichier. L'outil arrondit 62,5 % à 62 %. Les trois dernières lignes disent où ajouter des tests.

## Étape 3. 100 % des instructions, mais pas des branches

Cette commande ajoute un client premium à 100 dirhams.

```powershell
PS> python couverture.py prix.py a_payer "(600, True)" "(100, True)"
a_payer(600, True) -> 540.0
a_payer(100, True) -> 120.0
Instructions : 7/7 = 100 %
Branches     : 7/8 = 88 %
Branche jamais prise : ligne 6 vers 8
```

Toutes les instructions sont exécutées, mais aucun client ordinaire n'a été testé.

## Étape 4. À toi

Trouve **deux** tests qui donnent 100 % aux deux mesures.

Cette commande joue la solution : tout vrai, puis tout faux.

```powershell
PS> python couverture.py prix.py a_payer "(600, True)" "(100, False)"
a_payer(600, True) -> 540.0
a_payer(100, False) -> 130
Instructions : 7/7 = 100 %
Branches     : 8/8 = 100 %
```

Les deux taux sont à 100 %, avec deux tests seulement.

## Étape 5. La boucle

Combien d'appels faut-il pour couvrir toutes les branches de `total` ?

Cette commande essaie une liste avec un seul prix positif.

```powershell
PS> python couverture.py prix.py total "([5],)"
total([5],) -> 5
Instructions : 5/5 = 100 %
Branches     : 5/6 = 83 %
Branche jamais prise : ligne 18 vers 17
```

La branche manquante est le cas « prix non positif, on passe au suivant ».

Cette commande ajoute un prix négatif dans la même liste.

```powershell
PS> python couverture.py prix.py total "([5, -1],)"
total([5, -1],) -> 5
Instructions : 5/5 = 100 %
Branches     : 6/6 = 100 %
```

Un seul appel suffit. La virgule avant la parenthèse fermante est nécessaire en Python pour un seul argument.

## Étape 6. Un défaut malgré 100 %

Cette commande divise une somme entre zéro personne.

```powershell
PS> python couverture.py prix.py part "(10, 0)"
part(10, 0) -> ERREUR ZeroDivisionError : division by zero
Instructions : 1/1 = 100 %
Branches     : 0/0 = 100 %
```

La couverture est complète et le défaut est bien là. La couverture mesure ce qui est **exécuté**, pas ce qui est **juste**. L'analyse des valeurs limites aurait proposé zéro.

## Exercice

Quelle couverture donne `total` avec une liste vide ? Prévois, puis vérifie avec `"([],)"`.

**Solution** : 3 instructions sur 5 (60 %) et 2 branches sur 6 (33 %).
