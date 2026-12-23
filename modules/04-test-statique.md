# 4. Le test statique et les revues
> Trouver des défauts sans exécuter le logiciel, choisir le bon type de revue et connaître chaque rôle.

=== titre | Le test statique et les revues
Trouver des défauts sans rien exécuter
@@ Ici Idriss Kriouile, Tech Lead Automation et QA. Dans ce module, nous allons trouver des défauts sans lancer une seule fois le logiciel. Tu verras pourquoi c'est rentable, comment se déroule une revue, et comment choisir entre les quatre types que l'examen te demande de connaître.

=== definition | Le test statique
Test statique
Examen d'un produit de travail sans l'exécuter, par des personnes ou par un outil.
Exemple : relire une exigence à deux, ou lancer un analyseur de code.
@@ Le test statique examine un produit de travail sans l'exécuter. Il existe sous deux formes. La première est la revue. Des personnes lisent et discutent. On peut relire presque tout : une exigence, une story, du code, un plan de test, un contrat, un manuel.
@@ La seconde est l'analyse statique. Un outil examine le produit. Il lui faut une structure, comme du code, un modèle ou un texte avec une syntaxe précise.
@@ Il y a une limite. Si un humain ne peut pas comprendre le produit, et qu'un outil n'a pas le droit de l'analyser, le test statique ne convient pas. C'est le cas d'un programme acheté sans son code source.

=== schema | Pourquoi relire tôt est rentable
```mermaid
flowchart LR
  A["Exigence ambiguë"] --> B["Conception fausse"]
  B --> C["Code faux"]
  C --> D["Test faux"]
  D --> E["Client mécontent"]
  R["Revue"] -->|"arrête ici"| A
```
@@[A] Regarde comment un seul défaut se propage quand personne ne le voit. Une exigence dit : le système répond rapidement. Personne ne demande ce que veut dire rapidement.
@@[B,C,D] Le concepteur imagine cinq secondes. Le développeur code pour cinq secondes. Le testeur, lui aussi, écrit un test à cinq secondes. Le test passe au vert, puisque tout le monde partage la même supposition.
@@[E,R] Le client attendait une seconde. Il faut reprendre la conception, le code et le test. Une question de deux minutes pendant une revue aurait suffi. C'est la valeur du test statique : arrêter le défaut avant qu'il ne fasse des petits.

=== comparaison | Statique et dynamique
## Test statique
- Trouve le défaut lui-même
- Tout document lisible
- Voit le code inaccessible
- Mesure la maintenabilité
## Test dynamique
- Trouve une défaillance
- Seulement ce qui s'exécute
- Voit la lenteur réelle
- Mesure la performance
@@ Ces deux façons de tester ont le même but : trouver des défauts. Mais elles ne trouvent pas les mêmes, elles se complètent.
@@[g] Le test statique montre directement le défaut. Tu lis la ligne, elle est fausse, tu la corriges. Pas besoin de débogage pour chercher la cause.
@@[d] Le test dynamique montre une défaillance. Il faut ensuite chercher le défaut qui l'a provoquée.
@@[g] Seul le test statique s'applique à un document, ou à un morceau de code que rien n'atteint jamais.
@@[d] Mais seul le test dynamique te dira que la page met neuf secondes à répondre quand deux cents personnes se connectent.

=== points | Les défauts faciles à voir en statique
- Exigences ambiguës, contradictoires ou manquantes
- Variable sans valeur, code dupliqué ou jamais atteint
- Écart avec une règle de codage ou une norme
- Interface mal décrite, faille de sécurité connue
- Critère d'acceptation sans aucun test
@@ Voici les défauts que le test statique trouve plus facilement, ou à moindre coût. Les défauts d'exigence d'abord. Une phrase à double sens, deux règles qui se contredisent, un cas oublié.
@@ Les défauts de code ensuite. Une variable utilisée avant de recevoir une valeur, un bloc copié trois fois, un code que rien n'atteint.
@@ Les écarts à une règle, par exemple un nom de fonction qui ne respecte pas la convention de l'équipe.
@@ Les interfaces mal décrites entre deux systèmes, et certaines failles de sécurité, comme une saisie envoyée directement à la base de données.
@@ Et enfin les trous dans la couverture : un critère d'acceptation qui n'a aucun test. Un simple tableau de traçabilité suffit à le voir.

=== points | Des retours tôt et souvent
- Le métier voit une ébauche, pas un produit fini
- Un malentendu se corrige en une conversation
- L'outil d'analyse répond dès l'envoi du code
- L'équipe garde son énergie pour l'important
@@ Le programme insiste aussi sur les retours des parties prenantes, c'est-à-dire des personnes concernées par le produit. Il les veut précoces et fréquents.
@@ Montre une ébauche d'écran au métier dès la première semaine. Il dira peut-être : ce n'est pas du tout ce que je demandais. C'est une excellente nouvelle, à ce moment-là.
@@ Une incompréhension coûte alors une discussion, et non trois mois de travail à refaire.
@@ Côté code, l'analyseur statique signale un problème dès que le développeur envoie son travail, avant même les tests.
@@ Et comme les malentendus diminuent, l'équipe peut se concentrer sur ce qui a le plus de valeur et sur les risques les plus élevés.

=== code | Un exemple d'analyse à l'œil
```python
def frais_livraison(montant, pays):
    if montant > 500:
        frais = 0
    elif pays == "Maroc":
        frais = 30
    return frais
    print("calcul terminé")
```
@@ Faisons une revue de code ensemble. Cette fonction calcule des frais de livraison. Lis-la pendant quelques secondes. Je vois au moins trois questions à poser.
@@[2-5] Que se passe-t-il pour une commande de deux cents dirhams vers la France ? Aucune des deux conditions n'est vraie. La variable frais ne reçoit jamais de valeur, et la fonction s'arrête avec une erreur.
@@[7] La dernière ligne se trouve après le retour. Elle ne sera jamais exécutée. Un test dynamique ne pourrait pas te la montrer.
@@[2] Et la limite ? L'exigence dit-elle plus de cinq cents, ou à partir de cinq cents ? Le code ne peut pas répondre. C'est une question pour l'auteur, pas encore un défaut.

=== exercice | Trouve les défauts de cette exigence
- « Le système doit répondre rapidement et bloquer le compte
- après plusieurs échecs, sauf pour les administrateurs,
- qui sont bloqués après 3 échecs. »
@@ À ton tour, sur du texte cette fois. Voici une exigence inventée, mais très réaliste.
@@ Le système doit répondre rapidement et bloquer le compte après plusieurs échecs, sauf pour les administrateurs, qui sont bloqués après trois échecs.
@@ Mets la vidéo en pause. Trouve au moins quatre défauts, et essaie d'écrire une meilleure version.

=== points | Correction : quatre défauts et une réécriture
- « Rapidement » : aucune mesure
- « Plusieurs » : aucun nombre
- « Sauf » puis « bloqués » : contradiction
- Deux exigences dans une seule phrase, et rien sur le déblocage
@@ Voici ce que j'ai trouvé. Tu as peut-être vu autre chose, et c'est normal : plusieurs regards valent mieux qu'un. Le mot rapidement ne se mesure pas. On ne peut pas écrire de test avec ce mot.
@@ Le mot plusieurs est flou. Est-ce trois, cinq ou dix échecs ? Et dans quel délai ?
@@ Le mot sauf annonce que les administrateurs ne sont pas bloqués, et la suite dit le contraire.
@@ Enfin, la phrase mélange deux sujets, et elle oublie le déblocage. Une version testable dirait : le compte est bloqué quinze minutes après cinq échecs de suite, ou après trois échecs pour un administrateur. La réponse à la connexion arrive en moins de deux secondes.

=== schema | Les cinq activités d'une revue
```mermaid
flowchart LR
  A["Planifier"] --> B["Lancer"]
  B --> C["Relire seul"]
  C --> D["Analyser ensemble"]
  D --> E["Corriger et rapporter"]
```
@@[A] Une revue bien menée suit cinq activités. On les adapte à la taille du document. La planification fixe le but, le périmètre, les personnes, le temps disponible et les critères de sortie.
@@[B,C] Le lancement s'assure que chacun a le document, comprend son rôle et peut commencer. Vient la revue individuelle. Chacun lit seul et note ses anomalies, ses questions et ses recommandations. C'est l'étape la plus importante, et la plus souvent sautée.
@@[D,E] Ensuite, on communique et on analyse. Une anomalie n'est pas encore un défaut. Le groupe lui donne un statut, un responsable et une action. Enfin, l'auteur corrige, on vérifie les critères de sortie, et on publie le résultat.

=== tableau | Les rôles d'une revue
| Rôle | Ce qu'il fait |
|---|---|
| Manager | décide quoi relire, donne les moyens |
| Auteur | crée et corrige le document |
| Modérateur | anime la réunion |
| Scribe | note anomalies et décisions |
| Réviseur | cherche les anomalies |
| Responsable de revue | organise l'ensemble |
@@[1] Six rôles sont à connaître. Une même personne peut en tenir plusieurs, sauf exception que nous verrons. Le manager décide de ce qui sera relu et donne du temps et des personnes. Il n'anime pas forcément.
@@[2,3,4] L'auteur a écrit le document, et c'est lui qui le corrige. Le modérateur, aussi appelé facilitateur, fait avancer la réunion et protège la parole de chacun. Le scribe note les anomalies et les décisions.
@@[5,6] Le réviseur lit et cherche. Ce peut être un collègue, un spécialiste, ou quelqu'un du métier. Le responsable de la revue porte l'ensemble : qui participe, où et quand. Ne le confonds pas avec le modérateur, qui s'occupe de la réunion.

=== tableau | Quatre types de revue
| Type | Mené par | But principal |
|---|---|---|
| Informelle | personne de précis | trouver des anomalies |
| Walkthrough | l'auteur | expliquer, former, s'accorder |
| Revue technique | un modérateur | décider sur un sujet technique |
| Inspection | un responsable, pas l'auteur | trouver le maximum |
@@ Les revues vont de la plus légère à la plus formelle. Pour chacune, retiens qui mène et dans quel but.
@@[1,2] La revue informelle n'a pas de processus défini. Un collègue relit ton message ou ton code en cinq minutes. Le walkthrough, ou relecture guidée, est mené par l'auteur. Il fait parcourir son travail au groupe. C'est très bon pour former des nouveaux et obtenir un accord.
@@[3] La revue technique réunit des personnes qualifiées, avec un modérateur. On veut un accord ou une décision sur un problème technique.
@@[4] L'inspection est la plus formelle. Elle suit tout le processus et mesure ses résultats. L'auteur ne peut y être ni responsable de la revue ni scribe.

=== quiz | Quelle revue choisir ?
Le code d'un freinage automatique doit être relu, avec des mesures et des preuves pour l'audit.
A. Revue informelle
B. Walkthrough
C. Revue technique
D. Inspection
Réponse : D
@@ Question. Le code d'un freinage automatique doit être relu, avec des mesures et des preuves pour un audit. Choisis-tu une revue informelle, un walkthrough, une revue technique ou une inspection ?
@@ Cherche dans l'énoncé les mots qui indiquent le degré de formalité.
@@ C'est la D, l'inspection. Les mots mesures, preuves et audit demandent le processus complet. La revue informelle ne laisse pas de trace. Le walkthrough sert surtout à expliquer. La revue technique sert à trancher un choix, elle ne vise pas le maximum d'anomalies.

=== points | Étude de cas : la revue qui tourne mal
- 90 pages, 12 personnes, 3 heures de réunion
- Personne n'a lu le document avant
- L'auteur anime et se défend
- Le directeur note qui a fait le plus d'erreurs
@@ Un cas d'école, malheureusement crédible. Regardons cette réunion et cherchons ce qui ne va pas. Quatre-vingt-dix pages, c'est trop. On découpe en morceaux et on relit en plusieurs fois, sinon l'attention disparaît au bout d'une heure.
@@ Personne n'a lu avant. La revue individuelle a été sautée, faute de temps prévu. Le manager doit donner ce temps.
@@ L'auteur anime et se défend. Il faut un modérateur, qui ramène la discussion vers le document et non vers la personne.
@@ Le pire est le dernier point. Évaluer les personnes n'est jamais un objectif de revue. Si l'on compte les erreurs de chacun, plus personne ne montrera son travail.

=== points | Les facteurs de succès
- Un objectif clair et des critères de sortie mesurables
- Le bon type de revue, sur de petits morceaux
- Du temps pour se préparer
- Des retours à l'auteur, et une ambiance de confiance
@@ Retournons ces erreurs, et nous obtenons les facteurs de succès du programme. On sait pourquoi on relit et quand on a fini. Par exemple : aucune anomalie majeure sans décision.
@@ On choisit la revue selon le but et le risque. Pas d'inspection pour une note interne, pas de lecture rapide pour un freinage.
@@ On réserve du temps de lecture dans le calendrier, comme pour n'importe quel travail.
@@ Et l'auteur reçoit un retour utile. On dit : la section trois ne dit pas ce qui se passe en cas de refus. Le document s'améliore, et l'équipe apprend.

=== points | À retenir
- Statique : le défaut. Dynamique : la défaillance
- Cinq activités, dont la lecture individuelle
- L'auteur mène le walkthrough, jamais l'inspection
- On juge le document, pas la personne
@@ Résumons. Le test statique trouve directement des défauts, très tôt, y compris dans des documents. Le test dynamique reste nécessaire pour ce qui se voit seulement à l'exécution.
@@ Une revue se planifie, se lance, se lit seul, s'analyse à plusieurs, puis se corrige.
@@ L'auteur mène le walkthrough. Dans une inspection, il ne dirige pas et ne prend pas les notes.
@@ Et toujours, on parle du produit. Dans le prochain module, nous attaquons le chapitre qui rapporte le plus de points : la conception des tests, avec les partitions d'équivalence et les valeurs limites. Prépare une feuille, on va compter.
