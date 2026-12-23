# 5. Partitions d'équivalence et valeurs limites
> Concevoir peu de tests mais les bons, et calculer une couverture par partitions puis par valeurs limites à deux et trois valeurs.

=== titre | Partitions et valeurs limites
Les deux techniques les plus utiles du métier
@@ Ici Idriss Kriouile, Tech Lead Automation et QA. Nous entrons dans le chapitre quatre, celui qui rapporte onze points. Dans ce module, deux techniques seulement, mais tu les utiliseras chaque semaine : les partitions d'équivalence et les valeurs limites. Prends ta feuille.

=== schema | Trois familles de techniques
```mermaid
flowchart TD
  T["Techniques de test"] --> N["Boîte noire"]
  T --> B["Boîte blanche"]
  T --> X["Expérience"]
  N --> N1["la spécification"]
  B --> B1["la structure du code"]
  X --> X1["le savoir du testeur"]
```
@@[N,N1] D'abord, situons-nous. Le programme classe les techniques en trois familles, selon la source des tests. En boîte noire, on part de la spécification. On ne regarde pas le code. Si le code est réécrit avec le même comportement, les tests restent valables.
@@[B,B1,X,X1] En boîte blanche, on part de la structure interne. On verra cela dans le module sept. Avec l'expérience, on part de ce que le testeur sait déjà des erreurs habituelles. Ce sera le module huit. Aucune famille ne remplace les autres. Aujourd'hui, nous restons en boîte noire.

=== definition | L'idée de la partition
Partition d'équivalence
Groupe de données que le système devrait traiter de la même façon.
Exemple : tous les âges de 18 à 64 ans paient le plein tarif.
@@ Imagine une billetterie de musée. Vas-tu tester l'âge de dix-huit ans, puis dix-neuf, puis vingt, jusqu'à soixante-quatre ? Non. Tu sens bien que ces valeurs se ressemblent.
@@ Une partition d'équivalence regroupe les valeurs traitées de la même façon. Si une valeur du groupe révèle un défaut, les autres devraient le révéler aussi. Une seule valeur par groupe suffit donc.
@@ Les partitions ne se recouvrent pas, et aucune n'est vide. Elles existent pour les entrées, mais aussi pour les résultats, les durées ou les configurations.

=== tableau | Exemple : le tarif du musée
| Âge | Résultat | Test choisi |
|---|---|---|
| moins de 0 | refusé | -3 |
| 0 à 11 | gratuit | 7 |
| 12 à 17 | demi-tarif | 15 |
| 18 à 64 | plein tarif | 40 |
| 65 et plus | tarif senior | 70 |
@@[1] Appliquons cela. L'âge est un nombre entier d'années. On lit la règle et on trace les groupes. Un âge négatif n'a pas de sens. C'est une partition invalide : le système doit la refuser.
@@[2,3,4,5] De zéro à onze ans, c'est gratuit. De douze à dix-sept ans, c'est demi-tarif. De dix-huit à soixante-quatre ans, plein tarif. À partir de soixante-cinq ans, tarif senior.
@@ Cinq partitions, donc cinq tests au minimum. J'ai choisi une valeur bien au milieu de chaque groupe. Garde ce détail en tête, il va nous jouer un tour.

=== points | Calculer la couverture des partitions
- Couverture = partitions exercées / partitions identifiées
- L'équipe a testé 7, 9, 40 et 70
- 7 et 9 sont dans la même partition
- 3 partitions sur 5 : 60 %
@@ Première question de calcul typique. Elle paraît facile, et elle contient un piège. La couverture est le nombre de partitions exercées, divisé par le nombre de partitions identifiées.
@@ L'équipe annonce fièrement quatre tests : sept ans, neuf ans, quarante ans et soixante-dix ans.
@@ Mais sept et neuf tombent dans le même groupe, le gratuit. Le second n'ajoute rien à la couverture.
@@ On a donc touché le gratuit, le plein tarif et le senior. Trois partitions sur cinq, soit soixante pour cent. On compte des partitions, jamais des tests.

=== tableau | Plusieurs paramètres : Each Choice
| Test | Billet | Tarif | Paiement |
|---|---|---|---|
| 1 | simple | gratuit | carte |
| 2 | retour | demi | espèces |
| 3 | simple | plein | bon |
| 4 | retour | senior | carte |
@@ Et avec plusieurs paramètres ? Le programme demande une couverture simple, appelée Each Choice. Chaque partition de chaque paramètre doit apparaître au moins une fois.
@@ Ici, nous avons deux types de billet, quatre tarifs et trois moyens de paiement. Combien de tests au minimum ? Autant que la liste la plus longue, donc quatre.
@@[1,2,3,4] Le premier test prend une valeur dans chaque liste. Le deuxième prend trois valeurs nouvelles. Ensuite, les listes courtes sont épuisées. On répète leurs valeurs pour finir la liste des tarifs.
@@ Si l'on voulait toutes les combinaisons, il faudrait multiplier : deux fois quatre fois trois, soit vingt-quatre tests. Ce n'est pas ce que demande Each Choice.

=== points | Une seule valeur invalide par test
- Test : âge -3 et paiement inconnu en même temps
- Le système refuse l'âge et s'arrête là
- Le contrôle du paiement n'est jamais exercé
- Un défaut peut en masquer un autre
@@ Un conseil pour les partitions invalides. N'en mets qu'une seule dans chaque test. Suppose que tu testes un âge négatif et un moyen de paiement inconnu dans le même formulaire.
@@ Le système voit l'âge, affiche un refus et s'arrête. Ton test passe au vert.
@@ Mais tu n'as rien appris sur le paiement. Peut-être que le contrôle n'existe même pas.
@@ C'est ce que l'on appelle le masquage de défaut. Deux tests séparés coûtent un peu plus, et ils disent la vérité sur chaque contrôle.

=== definition | Les valeurs limites
Valeur limite
Le minimum ou le maximum d'une partition ordonnée.
Exemple : pour une quantité de 1 à 10, les limites sont 0, 1, 10 et 11.
@@ Passons à la seconde technique. Les développeurs se trompent souvent au bord : un strictement plus grand au lieu d'un plus grand ou égal, une limite décalée d'une unité, une limite oubliée.
@@ L'analyse des valeurs limites teste donc les bords. Elle ne marche que si les valeurs ont un ordre. Des âges ou des montants, oui. Des couleurs ou des pays, non.
@@ Prenons une quantité commandée, entre un et dix. Il y a trois partitions : zéro et moins, un à dix, onze et plus. Les limites sont zéro, un, dix et onze, car les partitions invalides ont aussi un bord.

=== comparaison | Deux valeurs ou trois valeurs
## Version à 2 valeurs
- La limite
- Sa voisine d'en face
- Ici : 0, 1, 10, 11
- 4 éléments
## Version à 3 valeurs
- La limite
- Ses deux voisines
- Ici : -1, 0, 1, 2, 9, 10, 11, 12
- 8 éléments
@@[g] Il existe deux versions, et l'énoncé te dira toujours laquelle utiliser. Avec deux valeurs, on prend chaque limite et sa voisine la plus proche dans la partition d'à côté. Pour un, la voisine est zéro. Pour dix, la voisine est onze. Cela donne quatre valeurs.
@@[d] Avec trois valeurs, on prend chaque limite et ses deux voisines. Zéro donne moins un, zéro, un. Un donne zéro, un, deux. Dix donne neuf, dix, onze. Onze donne dix, onze, douze.
@@[d] On enlève les doublons, et il reste huit valeurs : moins un, zéro, un, deux, neuf, dix, onze et douze. Beaucoup oublient moins un et douze. Elles comptent, parce que zéro et onze sont aussi des limites.

=== schema | Pourquoi une troisième valeur ?
```mermaid
flowchart LR
  E["Règle : au plus 10"] --> C["Codé : égal à 10"]
  C --> T1["Test 10 : passe"]
  C --> T2["Test 11 : passe"]
  C --> T3["Test 9 : échoue"]
```
@@[E,C] À quoi sert cette troisième valeur ? Voici un défaut qui échappe à la version à deux valeurs. La règle dit : au plus dix. Le développeur écrit par erreur : égal à dix.
@@[T1,T2] Tu testes dix. Le système accepte. C'est le résultat attendu, le test passe. Tu testes onze. Le système refuse. C'est encore le résultat attendu.
@@[T3] Tu testes neuf. Le système refuse, alors qu'il devrait accepter. Le défaut est enfin visible. La version à trois valeurs est donc plus forte, mais elle demande plus de tests. On la garde pour les règles les plus risquées.

=== points | Calculer la couverture des limites
- Tests joués : 1, 5 et 10
- 2 valeurs : 1 et 10 sur 4 éléments, soit 50 %
- 3 valeurs : 1 et 10 sur 8 éléments, soit 25 %
- La valeur 5 n'est le bord de rien
@@ Calculons une couverture, toujours avec la quantité de un à dix. L'équipe a joué trois tests : un, cinq et dix.
@@ Avec la version à deux valeurs, les éléments sont zéro, un, dix et onze. Un et dix y sont. Deux sur quatre, soit cinquante pour cent.
@@ Avec la version à trois valeurs, il y a huit éléments. Les mêmes tests en touchent toujours deux. Deux sur huit, soit vingt-cinq pour cent.
@@ La valeur cinq est utile comme représentante de sa partition, mais elle n'ajoute rien ici. La méthode ne change jamais : je liste les éléments, je coche ceux qui sont touchés, je divise.

=== points | Attention à l'unité et au pas
- Prix de 5,00 à 20,00 : les voisines sont 4,99 et 20,01
- Date : la voisine est le jour d'avant ou d'après
- Longueur de texte : -1 n'existe pas
- L'énoncé donne le pas : cherche-le
@@ Quel est le voisin d'une valeur ? Cela dépend de la plus petite différence possible, que l'on appelle le pas.
@@ Pour un prix avec deux décimales, la voisine de cinq dirhams n'est pas quatre. C'est quatre dirhams et quatre-vingt-dix-neuf centimes.
@@ Pour une date, c'est la veille ou le lendemain. Pense alors aux fins de mois et au vingt-neuf février.
@@ Pour une longueur, zéro est le minimum absolu. Un texte de moins un caractère n'existe pas, donc cette valeur sort du calcul.
@@ À l'examen, souligne l'unité dans l'énoncé avant de commencer. Beaucoup de points se perdent là.

=== tableau | Un cas complet : les frais d'envoi
| Montant | Frais | Limites |
|---|---|---|
| 0,01 à 199,99 | 30 | 0,01 et 199,99 |
| 200,00 à 499,99 | 15 | 200,00 et 499,99 |
| 500,00 et plus | 0 | 500,00 |
@@[1] Prenons un cas plus réaliste, avec des décimales. Des frais d'envoi dépendent du montant de la commande. Jusqu'à cent quatre-vingt-dix-neuf dirhams et quatre-vingt-dix-neuf centimes, on paie trente dirhams.
@@[2,3,1] À partir de deux cents, on paie quinze. À partir de cinq cents, c'est gratuit. La version à deux valeurs donne les cinq bords affichés. Il n'y a pas de limite haute après cinq cents, et l'énoncé précise qu'un centime est le minimum possible.
@@[2] Imagine maintenant que le code dise strictement plus grand que deux cents. Quelle valeur le montre ? Seulement deux cents exactement. À cent quatre-vingt-dix-neuf ou à trois cents dirhams, le résultat reste bon.

=== terminal | Les tests du milieu ne voient rien
```console
PS> python test_regles.py TestPartitions
..
----------------------------------------------------------------------
Ran 2 tests in 0.000s

OK
```
@@ Passons à la pratique. Dans le premier TP, un petit programme Python calcule le tarif du musée. J'y ai caché un défaut exprès.
@@[1,2-6] Je lance les tests par partitions, avec les valeurs du milieu : moins trois, sept, quinze, quarante et soixante-dix. Deux points, puis OK. Tout passe. À ce stade, beaucoup d'équipes livreraient. Pourtant, le défaut est là. Le premier principe se vérifie : ne rien trouver ne prouve rien.

=== terminal | Les limites révèlent le défaut
```console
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
Ran 2 tests in 0.002s

FAILED (failures=1)
```
@@[2-4] J'ajoute maintenant les valeurs limites, et je relance. La lettre F annonce un échec. La ligne qui commence par FAIL donne même la donnée fautive : l'âge de douze ans.
@@[7-9] Le programme répond gratuit, alors que l'on attendait demi. Dans le code, la comparaison dit inférieur ou égal à douze, au lieu de strictement inférieur.
@@ Voilà le défaut typique du bord. Onze ans et treize ans donnent un bon résultat. Seul l'âge de douze ans, exactement sur la limite, le montre.

=== exercice | La chambre froide
- Température entière correcte de 2 à 8 degrés inclus
- En dessous : alarme froide. Au-dessus : alarme chaude
- 1. Donne les limites à 2 valeurs, puis à 3 valeurs
- 2. Couverture à 2 valeurs des tests 1, 2, 5 et 9 ?
@@ À toi de calculer. Une chambre froide doit rester entre deux et huit degrés inclus, en degrés entiers. En dessous, une alarme froide sonne. Au-dessus, une alarme chaude sonne.
@@ Donne les valeurs à tester en version à deux valeurs, puis à trois valeurs. Ensuite, calcule la couverture à deux valeurs obtenue par les tests un, deux, cinq et neuf.
@@ Mets la vidéo en pause. Écris d'abord les partitions, puis leurs bords, puis les voisines.

=== tableau | Correction de l'exercice
| Question | Réponse |
|---|---|
| Limites | 1, 2, 8, 9 |
| 2 valeurs | 1, 2, 8, 9 |
| 3 valeurs | 0, 1, 2, 3, 7, 8, 9, 10 |
| Couverture | 3 sur 4, soit 75 % |
@@[1,2] Il y a trois partitions. Leurs bords sont un, deux, huit et neuf. La version à deux valeurs donne exactement ces quatre valeurs.
@@[3] À trois valeurs, on ajoute les voisines de chaque bord. Zéro et trois autour de un et deux. Sept et dix autour de huit et neuf. Total : huit valeurs.
@@[4] Les tests un, deux et neuf touchent trois éléments sur quatre. La couverture est de soixante-quinze pour cent. Cinq ne compte pas, et il manque huit.

=== points | À retenir
- Partition : même traitement, une valeur suffit
- Each Choice : la taille de la plus longue liste
- 2 valeurs : la limite et sa voisine d'en face
- 3 valeurs : la limite et ses deux voisines
@@ Résumons. Une partition regroupe des valeurs traitées de la même façon, et une seule valeur la couvre.
@@ Avec plusieurs paramètres et Each Choice, le minimum est la taille de la plus longue liste.
@@ Les valeurs limites demandent des données ordonnées. À deux valeurs, la limite et sa voisine de l'autre partition.
@@ À trois valeurs, la limite et ses deux voisines, sans doublon. Et on n'oublie pas les bords des partitions invalides. Dans le prochain module, le résultat ne dépendra plus d'une seule valeur, mais d'une combinaison, puis d'une histoire : tables de décision et transitions d'état.
