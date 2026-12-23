# 7. Boîte blanche : instructions et branches
> Calculer la couverture des instructions et des branches, et savoir ce que cent pour cent garantit vraiment.

=== titre | Boîte blanche
Couverture des instructions et couverture des branches
@@ Ici Idriss Kriouile, Tech Lead Automation et QA. Jusqu'ici, nous avons testé sans regarder le code. Maintenant, on ouvre la boîte. Tu vas apprendre à mesurer ce que tes tests exécutent vraiment, et surtout à ne pas te laisser tromper par un beau cent pour cent.

=== points | Pourquoi regarder le code ?
- La spécification peut être vague ou ancienne
- Le code peut contenir un cas que personne n'a écrit
- La mesure est objective
- Elle montre quels tests ajouter
@@ Pourquoi ne pas se contenter de la boîte noire ? Pour quatre raisons. La spécification est parfois incomplète. Le code, lui, dit tout ce que le programme fait réellement.
@@ Un développeur a peut-être ajouté une règle de secours que personne ne t'a signalée. Aucun test tiré de la spécification ne passera par là.
@@ La couverture du code est un nombre calculé par un outil. Ce n'est pas une impression.
@@ Et quand il manque quelque chose, l'outil te montre la ligne. Tu sais alors quel test écrire. Voilà le bon usage : la couverture sert à trouver des trous.

=== definition | La couverture des instructions
Couverture des instructions
Instructions exécutables exercées par les tests, divisées par le total des instructions exécutables.
Exemple : 45 instructions sur 60, soit 75 %.
@@ Première mesure, la plus simple. Une instruction exécutable est une ligne qui fait quelque chose : un calcul, une décision, un retour.
@@ On compte celles que les tests ont exécutées, et on divise par le total. Attention au piège de l'énoncé. Les commentaires, les lignes vides et le mot sinon tout seul ne sont pas exécutables. Si un module contient soixante instructions et douze lignes de commentaires, on divise par soixante, pas par soixante-douze.

=== definition | La couverture des branches
Branche
Passage du contrôle d'une instruction à la suivante. Elle est conditionnelle ou inconditionnelle.
Exemple : une décision « si » a deux branches, vrai et faux.
@@ Deuxième mesure. Une branche est un passage entre deux points du programme. Certaines branches sont inconditionnelles : le code s'enchaîne, il n'y a pas de choix. D'autres sont conditionnelles : elles partent d'une décision.
@@ Une décision si a toujours deux sorties, le vrai et le faux, même quand on n'a pas écrit de sinon. C'est exactement là que se cachent les tests oubliés. La couverture des branches compte les passages empruntés, divisés par tous les passages.

=== code | La fonction que nous allons mesurer
```python
def a_payer(montant, premium):
    prix = montant            # 1
    if premium:               # 2
        prix = montant * 0.9  # 3
    if montant > 500:         # 4
        port = 0              # 5
    else:
        port = 30             # 6
    return prix + port        # 7
```
@@ Voici notre fonction. Elle calcule ce que paie un client, avec une remise et des frais de port. J'ai numéroté les instructions dans les commentaires, de un à sept.
@@[2,3-4,5-8] La première copie le montant. Si le client est premium, il obtient dix pour cent de remise. Si le montant dépasse cinq cents, le port est gratuit. Sinon, il coûte trente dirhams. Remarque que le mot sinon n'a pas de numéro : il n'est pas exécutable.
@@[9] Enfin, on renvoie le total. Nous avons donc sept instructions.

=== schema | Le graphe de flot de contrôle
```mermaid
flowchart LR
  N1["1"] --> N2{"2"}
  N2 -->|"vrai"| N3["3"]
  N2 -->|"faux"| N4{"4"}
  N3 --> N4
  N4 -->|"vrai"| N5["5"]
  N4 -->|"faux"| N6["6"]
  N5 --> N7["7"]
  N6 --> N7
```
@@ Transformons ce code en dessin. Chaque nœud est une instruction, chaque flèche est une branche. On appelle cela un graphe de flot de contrôle.
@@[N1,N2,N3,N4] De un à deux, pas de choix. C'est une branche inconditionnelle. À la décision deux, le chemin se sépare. Vrai va vers trois, faux saute directement à quatre.
@@[N4,N5,N6,N7] À la décision quatre, il se sépare encore, vers cinq ou vers six. Puis tout se rejoint en sept. Compte les flèches avec moi : il y en a huit. Quatre sont conditionnelles, quatre ne le sont pas.

=== tableau | Un premier test
| Mesure | Exercé | Total | Couverture |
|---|---|---|---|
| Instructions | 1, 2, 3, 4, 5, 7 | 7 | 86 % |
| Branches | 5 flèches | 8 | 62,5 % |
@@ Premier test : un client premium, avec un montant de six cents dirhams. Suis le chemin dans ta tête. Un, deux, trois, parce qu'il est premium. Puis quatre, cinq, parce que six cents dépasse cinq cents. Puis sept.
@@[1,2] Six instructions sur sept ont été exécutées. Seule la six manque. Cela fait environ quatre-vingt-six pour cent. Côté flèches, nous en avons pris cinq sur huit. Soixante-deux virgule cinq pour cent. Le même test donne donc deux chiffres très différents. L'énoncé te dira lequel calculer.

=== terminal | Cent pour cent, vraiment ?
```console
PS> python couverture.py prix.py a_payer "(600, True)" "(100, True)"
a_payer(600, True) -> 540.0
a_payer(100, True) -> 120.0
Instructions : 7/7 = 100 %
Branches     : 7/8 = 88 %
Branche jamais prise : ligne 6 vers 8
```
@@ Ajoutons un second test : un client premium avec cent dirhams. J'utilise ici le petit outil de mesure fourni dans le troisième TP.
@@[1-3,4] Je lui donne le fichier, la fonction et les deux tests. Il affiche les deux résultats. Toutes les instructions ont été exécutées. Cent pour cent. Beaucoup d'équipes s'arrêtent ici, contentes.
@@[5-6] Mais une branche manque. De la ligne six à la ligne huit du fichier, c'est le cas où le client n'est pas premium. Nous n'avons testé aucun client ordinaire, et le premier chiffre ne nous a pas prévenus.

=== terminal | Deux tests bien choisis suffisent
```console
PS> python couverture.py prix.py a_payer "(600, True)" "(100, False)"
a_payer(600, True) -> 540.0
a_payer(100, False) -> 130
Instructions : 7/7 = 100 %
Branches     : 8/8 = 100 %
```
@@[2] Faut-il un troisième test ? Pas forcément. Il suffit de mieux choisir le second. Le premier client est premium et dépasse cinq cents dirhams. Il prend le côté vrai de chaque décision.
@@[3,4-5] Le second est ordinaire et paie cent dirhams. Il prend le côté faux de chaque décision. Deux tests, et les deux mesures atteignent cent pour cent. C'est une bonne méthode à l'examen : cherche un test qui dit vrai partout, et un autre qui dit faux partout, quand les conditions sont indépendantes.

=== schema | La relation à connaître par cœur
```mermaid
flowchart LR
  B["100 % des branches"] -->|"garantit"| I["100 % des instructions"]
  I -.->|"ne garantit pas"| B
  B -.->|"ne garantit pas"| Z["Zéro défaut"]
```
@@[B,I] Voici le résultat le plus demandé de ce chapitre. Si toutes les branches sont prises, toutes les instructions sont exécutées. La couverture des branches est la plus forte des deux.
@@[I,B,Z] L'inverse est faux. Nous venons de le voir avec notre client premium. Et aucune des deux ne garantit l'absence de défauts. Fais aussi attention aux chiffres partiels. Quatre-vingts pour cent des branches ne garantissent pas quatre-vingts pour cent des instructions. La garantie ne vaut qu'à cent.

=== terminal | Un défaut sous couverture complète
```console
PS> python couverture.py prix.py part "(10, 2)"
part(10, 2) -> 5.0
Instructions : 1/1 = 100 %
Branches     : 0/0 = 100 %

PS> python couverture.py prix.py part "(10, 0)"
part(10, 0) -> ERREUR ZeroDivisionError : division by zero
Instructions : 1/1 = 100 %
Branches     : 0/0 = 100 %
```
@@[1-4] Voici une fonction d'une seule ligne, qui partage une somme entre plusieurs personnes. Un test avec dix dirhams et deux personnes : cent pour cent partout.
@@[6-7,8-9] Pourtant, avec zéro personne, elle s'arrête sur une division par zéro. La couverture n'a pas bougé, car c'est la même ligne. Le défaut dépend de la valeur, pas du chemin. Les valeurs limites, elles, auraient pensé à zéro. Les deux familles de techniques se complètent.

=== code | Et avec une boucle ?
```python
def total(prix):
    somme = 0
    for p in prix:
        if p > 0:
            somme += p
    return somme
```
@@[3] Un cas qui fait hésiter beaucoup de candidats : la boucle. Cette fonction additionne les prix positifs d'une liste. Une boucle est aussi une décision. Soit il reste un élément et on entre, soit la liste est finie et on sort. Cela fait deux branches.
@@[4,2-6] La condition à l'intérieur en ajoute deux autres. Combien d'appels faut-il ? Un seul suffit, avec une liste qui contient cinq et moins un. Le premier élément est positif, le second ne l'est pas, puis la boucle se termine. Toutes les branches sont prises en un seul test.
@@ Mais ce test ne dit rien de la liste vide. Ici elle donne zéro, et c'est correct. Dans un calcul de moyenne, elle provoquerait une division par zéro.

=== points | Ce que la boîte blanche ne voit pas
- Une exigence oubliée : il n'y a pas de code à couvrir
- Une valeur particulière sur une ligne déjà couverte
- Un enchaînement précis de plusieurs branches
- Une mauvaise compréhension du besoin
@@ Faisons la liste des angles morts. Elle répond à beaucoup de questions d'examen. Le premier est le plus important : l'omission. Si le développeur a oublié la règle sur les frais internationaux, aucune ligne ne manque à la couverture. On ne peut pas couvrir ce qui n'existe pas.
@@ Le deuxième, nous venons de le voir avec la division par zéro.
@@ Le troisième : toutes les branches peuvent être prises, sans que toutes leurs combinaisons le soient. Un défaut peut attendre sur un chemin précis.
@@ Et le dernier : le code peut faire très bien la mauvaise chose.

=== points | Lire un chiffre de couverture en équipe
- Demander : couverture de quoi ?
- Regarder les trous avant le pourcentage
- Un test sans vérification couvre, mais ne teste rien
- Un objectif par risque, pas le même partout
@@ Dans la vie professionnelle, on te montrera souvent un pourcentage. Voici comment réagir. Demande d'abord ce qu'il mesure. Instructions, branches ou exigences, ce n'est pas la même chose.
@@ Ouvre ensuite le rapport et regarde ce qui n'est pas couvert. Un trou dans le calcul du paiement compte plus que dix trous dans l'affichage.
@@ Méfie-toi des tests qui appellent une fonction sans rien vérifier. Ils font monter le chiffre, et ils ne trouveront jamais un mauvais résultat.
@@ Enfin, demande plus là où le risque est fort. Imposer le même chiffre partout pousse les gens à écrire des tests faciles et inutiles.

=== points | L'ordre de travail conseillé
- D'abord la boîte noire, à partir de la règle
- Ensuite la mesure, avec un outil
- Puis des tests ajoutés pour les trous utiles
- La structure sert aussi en revue, sans exécuter
@@ Dans quel ordre combiner tout cela ? Voici une méthode simple. Commence par la spécification. Tes tests vérifieront ce que l'on attend, et non ce que le code fait déjà.
@@ Mesure ensuite la couverture. Tu découvriras souvent des messages d'erreur ou des cas de secours jamais exécutés.
@@ Pour chaque trou, pose une question : est-ce un cas utile à tester, ou un code mort à supprimer ? Les deux réponses font progresser le produit.
@@ Enfin, le raisonnement par la structure marche aussi sur du pseudo-code ou sur un schéma, pendant une revue. On n'a pas besoin d'attendre un programme qui tourne.

=== quiz | Que garantit cette couverture ?
Une suite atteint 100 % de couverture des branches. Qu'est-ce qui est garanti ?
A. Tous les chemins ont été exercés
B. Toutes les exigences sont réalisées
C. Toutes les instructions ont été exécutées
D. Il ne reste aucun défaut
Réponse : C
@@ Question. Une suite atteint cent pour cent de couverture des branches. Qu'est-ce qui est garanti : tous les chemins, toutes les exigences, toutes les instructions, ou l'absence de défauts ?
@@ Réfléchis, et élimine d'abord ce qui paraît trop beau.
@@ Réponse C, toutes les instructions exécutables. Les chemins sont des combinaisons de branches, il y en a bien plus. Les exigences oubliées n'ont pas de code. Et aucune mesure ne prouve l'absence de défauts, c'est le premier principe.

=== exercice | Le retrait au distributeur
- 1 lire solde et retrait
- 2 si retrait > solde : 3 afficher « refusé »
- sinon : 4 solde = solde - retrait
- puis 5 si solde < 100 : 6 afficher « solde bas »
- 7 afficher solde. Test : solde 1000, retrait 200
@@ À toi de calculer. Voici un retrait au distributeur, avec sept instructions numérotées. La décision cinq n'est atteinte que si le retrait est accepté.
@@ Un seul test est joué : solde de mille, retrait de deux cents. Calcule la couverture des instructions, puis celle des branches conditionnelles. Dis enfin combien de tests il faut au minimum pour couvrir toutes les branches.
@@ Mets la vidéo en pause. Dessine le graphe, puis suis le test avec ton doigt.

=== tableau | Correction de l'exercice
| Question | Calcul | Réponse |
|---|---|---|
| Instructions | 1, 2, 4, 5, 7 sur 7 | 71 % |
| Branches conditionnelles | 2 sur 4 | 50 % |
| Tests pour 100 % | refus, bas, normal | 3 |
@@[1] Le retrait est accepté, donc on passe par un, deux, quatre, cinq. Il reste huit cents dirhams, donc on saute six et on finit en sept. Cinq sur sept, environ soixante et onze pour cent.
@@[2] Il y a deux décisions, donc quatre branches conditionnelles. Nous avons pris le faux de la deuxième instruction et le faux de la cinquième. Deux sur quatre, cinquante pour cent.
@@[3] Il faut trois tests : un retrait refusé, un retrait qui laisse un solde bas, et un retrait normal. Deux ne suffisent pas, car un refus n'atteint jamais la seconde décision.

=== points | À retenir
- Instructions : ce qui est exécutable, sans les commentaires
- Une décision a toujours deux branches
- 100 % des branches garantit 100 % des instructions
- L'omission reste invisible en boîte blanche
@@ Résumons. Pour les instructions, on divise par ce qui est exécutable, et rien d'autre.
@@ Une décision a deux sorties, même sans sinon. Dessine le graphe, tu ne te tromperas plus.
@@ Les branches garantissent les instructions, jamais l'inverse, et seulement à cent pour cent.
@@ Enfin, le code ne te dira jamais ce qui a été oublié. Pour cela, il faut l'expérience du testeur et la discussion avec le métier. C'est justement le programme du module suivant.
