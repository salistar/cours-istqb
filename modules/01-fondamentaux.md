# 1. Pourquoi tester : l'examen et les fondamentaux
> Comprendre l'examen CTFL v4.0, définir le test et maîtriser la chaîne erreur, défaut, défaillance ainsi que les sept principes.

=== titre | Pourquoi tester
L'examen CTFL v4.0, le vocabulaire de base et les sept principes
@@ Bienvenue dans ce cours vidéo de préparation à la certification ISTQB Foundation. En douze modules, tu vas apprendre le vocabulaire, les techniques et les calculs dont tu as besoin pour l'examen, et surtout pour ton travail.

=== auteur | Ton formateur
@@ Je suis Idriss Kriouile, ingénieur QA senior, spécialisé en automatisation des tests et en qualité dans la CI/CD. Je suis aujourd'hui Tech Lead Automation et QA chez ALTEN.
@@ J'ai plus de huit ans d'expérience, dans la banque, la monétique, l'ERP industriel et le retail. J'ai encadré huit ingénieurs et formé plus de vingt collègues, et un vocabulaire de test commun est la première chose dont une équipe a besoin.

=== points | Ce que ce cours est, et ce qu'il n'est pas
- Les six chapitres du programme CTFL v4.0, expliqués simplement
- Des calculs détaillés et des exercices corrigés
- Quatre travaux pratiques à exécuter sur ton ordinateur
- Un cours indépendant, non accrédité par l'ISTQB
@@ Un mot sur le contrat entre nous. L'ISTQB est l'organisme international qui publie le programme et le glossaire du test logiciel. Son programme officiel s'appelle un syllabus.
@@ Nous allons suivre les six chapitres de ce programme, dans le même ordre, avec mes propres mots et mes propres exemples.
@@ À chaque technique, je pose le calcul étape par étape, puis je te donne un exercice. Prends une feuille et un crayon, tu en auras besoin.
@@ Les travaux pratiques demandent seulement Python et un tableur. Tu y trouveras des défauts cachés exprès, que tes tests devront révéler.
@@ Ce cours est indépendant. Il n'est pas accrédité, et toutes les questions sont inventées. Lis donc aussi le syllabus officiel, qui est gratuit : l'examen reprend ses mots.

=== tableau | L'examen en chiffres
| Élément | Valeur |
|---|---|
| Questions | 40, un point chacune |
| Réussite | 26 points, soit 65 % |
| Durée | 60 minutes |
| Hors langue maternelle | 75 minutes |
| Point négatif | aucun annoncé |
@@[1] Voyons d'abord la cible. CTFL veut dire Certified Tester Foundation Level, le premier niveau de la certification. L'examen compte quarante questions à choix multiples. Chaque question vaut un point.
@@[2,3,4] Il faut vingt-six points pour réussir, c'est-à-dire soixante-cinq pour cent. Tu as donc droit à quatorze erreurs. Tu disposes de soixante minutes. Si tu passes l'examen dans une langue qui n'est pas ta langue maternelle, tu as droit à un quart de temps en plus, soit soixante-quinze minutes.
@@[5] Les règles publiées ne prévoient aucun point négatif. Ne laisse donc jamais une question vide.

=== schema | Où sont les points
```mermaid
pie showData
  title Questions par chapitre
  "4. Conception des tests" : 11
  "5. Gestion des tests" : 9
  "1. Fondamentaux" : 8
  "2. Cycle de vie" : 6
  "3. Test statique" : 4
  "6. Outils" : 2
```
@@ Les quarante questions ne sont pas réparties également. Le chapitre quatre, la conception des tests, en apporte onze. Le chapitre cinq, la gestion, en apporte neuf.
@@ À eux deux, ils donnent la moitié des points et toutes les questions de calcul. C'est pour cela que nous leur consacrerons six modules sur douze.
@@ Mais regarde aussi le chapitre un : huit questions, presque sans calcul. Le module que tu suis en ce moment et le suivant valent donc un cinquième de l'examen.

=== tableau | Les trois niveaux de connaissance
| Niveau | On te demande de | Questions |
|---|---|---|
| K1 | te souvenir d'un terme | 8 |
| K2 | comprendre et comparer | 24 |
| K3 | appliquer une technique | 8 |
@@[1] Chaque question a un niveau de connaissance, noté par la lettre K. K un : te souvenir. On te demande de reconnaître une définition.
@@[2] K deux : comprendre. On te demande de comparer, de classer ou d'expliquer. C'est le plus gros du lot, avec vingt-quatre questions.
@@[3] K trois : appliquer. On te donne un petit cas, et tu calcules. Compte environ trois minutes pour chacune, contre une minute pour les autres.

=== definition | Tester, c'est plus que cliquer
Test
Ensemble d'activités qui découvrent des défauts et évaluent la qualité de produits de travail.
Exemple : relire une exigence est déjà du test, même si aucun logiciel ne tourne.
@@ Entrons dans le sujet. Que veut dire tester ? Beaucoup de gens répondent : cliquer partout pour voir si ça casse. C'est trop étroit.
@@ Le test est un ensemble d'activités. On y planifie, on analyse, on conçoit, on exécute, on communique. L'exécution n'en est qu'une partie.
@@ Il existe deux grandes familles. Le test dynamique fait tourner le logiciel. Le test statique examine un document ou du code, sans rien exécuter. Garde bien cette distinction, elle reviendra dans tout le cours.

=== points | Pourquoi teste-t-on ?
- Trouver des défauts et provoquer des défaillances
- Vérifier les exigences et les obligations légales
- Réduire le risque d'une qualité insuffisante
- Donner l'information nécessaire pour décider
@@ Quels sont les objectifs du test ? Il y en a plusieurs, et leur importance dépend du contexte. Le premier est évident : trouver des défauts avant les utilisateurs. C'est surtout l'objectif des tests de composants.
@@ Le deuxième est de vérifier que le produit respecte ce qui était demandé, y compris un contrat, une loi ou une norme.
@@ Le troisième est de réduire le risque. Une panne sur un paiement coûte plus cher qu'une faute d'orthographe dans l'aide.
@@ Le dernier est souvent oublié : informer. Le testeur ne décide pas seul de livrer. Il donne aux responsables des faits clairs pour qu'ils décident.

=== comparaison | Vérification et validation
## Vérification
- Respecte-t-on les exigences ?
- On compare à la spécification
- Le produit est bien construit
## Validation
- Répond-on au vrai besoin ?
- On compare à l'usage réel
- C'est le bon produit
@@[g] Le test répond à deux questions différentes. La première est la vérification. Le système respecte-t-il les exigences écrites ? On compare le produit à sa spécification.
@@[d] La seconde est la validation. Le système répond-il au besoin réel des utilisateurs, dans leur environnement de travail ? Prends un formulaire qui demande un numéro de fax obligatoire, comme prévu dans la spécification. La vérification réussit. Mais si plus aucun client n'a de fax, la validation échoue.

=== comparaison | Test et débogage
## Test
- Provoque une défaillance
- Ou montre un défaut
- Vérifie la correction
## Débogage
- Reproduit le problème
- Cherche la cause
- Corrige le code
@@[g] Autre confusion fréquente à l'examen : le test et le débogage. Le test montre qu'il y a un problème. Un test dynamique provoque une défaillance. Un test statique trouve directement le défaut.
@@[d] Le débogage commence ensuite. On reproduit le problème, on cherche sa cause, puis on la supprime. C'est une activité de développement.
@@ Enfin, le test revient. Un test de confirmation vérifie que la correction marche. Retiens donc l'ordre : tester, déboguer, puis tester de nouveau.

=== schema | De la cause racine à la défaillance
```mermaid
flowchart LR
  R["Cause racine"] --> E["Erreur humaine"]
  E --> D["Défaut dans le produit"]
  D -->|"si exécuté"| F["Défaillance visible"]
  V["Environnement"] --> F
```
@@ Voici le schéma le plus important de ce module. Quatre mots que le langage courant mélange, et que l'examen sépare.
@@[E,D] L'erreur est humaine. Quelqu'un se trompe, par fatigue, par manque de temps ou parce qu'il a mal compris. L'erreur produit un défaut. Le défaut se trouve dans un produit : du code, mais aussi une exigence, un script de test ou un fichier de configuration.
@@[F] Si le code défectueux est exécuté dans les bonnes conditions, une défaillance apparaît. C'est ce que l'on observe : un mauvais montant, un écran blanc, un arrêt.
@@[R,V] La cause racine explique pourquoi l'erreur a eu lieu. La traiter évite que des problèmes semblables reviennent. Attention, une défaillance peut aussi venir de l'environnement. Un champ magnétique ou un rayonnement peut perturber un composant électronique, sans aucun défaut dans le code.

=== tableau | La chaîne sur un exemple
| Terme | Où | Dans notre cas |
|---|---|---|
| Cause racine | la situation | aucun exemple chiffré |
| Erreur | la personne | confond « plus de » et « à partir de » |
| Défaut | le code | montant > 1000 |
| Défaillance | l'écran | pas de remise à 1000 |
@@[2] Prenons un cas d'école. Une boutique promet une remise à partir de mille dirhams. L'analyste lit trop vite et comprend : plus de mille dirhams. C'est l'erreur, elle est dans sa tête.
@@[3] Le code contient alors une comparaison stricte, plus grand que mille. C'est le défaut. Il est là même si personne ne s'en sert.
@@[4] Un client commande pour mille dirhams exactement et ne reçoit pas sa remise. C'est la défaillance. Avec mille un dirhams, on n'aurait rien vu.
@@[1] Et la cause racine ? Les exigences ne donnaient aucun exemple chiffré. Si l'équipe ajoute des exemples partout, elle évitera d'autres défauts du même genre.

=== quiz | Erreur, défaut ou défaillance ?
Une application affiche un solde négatif au lieu de zéro. Que voit l'utilisateur ?
A. Une erreur
B. Un défaut
C. Une défaillance
D. Une cause racine
Réponse : C
@@ Première question d'entraînement. Une application affiche un solde négatif au lieu de zéro. Que voit l'utilisateur : une erreur, un défaut, une défaillance ou une cause racine ?
@@ Réfléchis quelques secondes, et demande-toi où se trouve chaque chose.
@@ La bonne réponse est la C, une défaillance, car c'est un comportement observé. L'erreur est chez une personne. Le défaut est dans le code, l'utilisateur ne le voit pas. La cause racine est dans la situation de départ.

=== points | Les sept principes, de un à quatre
- 1. Le test montre la présence de défauts, pas leur absence
- 2. Le test exhaustif est impossible
- 3. Tester tôt économise du temps et de l'argent
- 4. Les défauts se regroupent
@@ L'ISTQB résume l'expérience du métier en sept principes. Il faut les comprendre assez bien pour les reconnaître dans une histoire. Voici les quatre premiers.
@@ Un. Trouver des défauts prouve qu'il y en a. Ne rien trouver ne prouve rien. Dis donc que le risque a baissé, jamais que le logiciel est parfait.
@@ Deux. On ne peut pas tout tester. Dix champs avec dix valeurs chacun donnent dix milliards de combinaisons. Il faut choisir, avec des techniques et avec les risques.
@@ Trois. Un défaut retiré dans une exigence ne crée pas de défaut dans la conception, puis dans le code. Plus on teste tôt, moins on paie.
@@ Quatre. Un petit nombre de modules contient souvent la plupart des défauts. On observe où ils se concentrent, et on y met plus d'effort.

=== points | Les sept principes, de cinq à sept
- 5. Les tests s'usent
- 6. Le test dépend du contexte
- 7. L'absence de défauts est une illusion
@@ Et voici les trois derniers, les plus souvent mal compris. Cinq. Les mêmes tests, répétés, trouvent de moins en moins de nouveaux défauts. Il faut renouveler les tests et les données. Attention : rejouer une suite de régression reste utile, car elle vérifie que rien n'a cassé.
@@ Six. On ne teste pas un jeu mobile comme un stimulateur cardiaque. Le risque, la loi, le délai et le métier changent l'approche.
@@ Sept. Un produit sans défaut connu, conforme à sa spécification, peut quand même échouer si personne n'en a besoin. Il faut aussi valider avec les utilisateurs.

=== exercice | Quel principe se cache derrière ?
- 1. « Tous les tests passent, donc il n'y a plus de défaut. »
- 2. « Deux modules sur trente causent la plupart des incidents. »
- 3. « La même suite n'a rien trouvé depuis un an. »
- 4. « On a livré la spécification, et personne ne s'en sert. »
@@ À toi de jouer. Je te donne quatre phrases entendues dans des équipes imaginaires. Pour chacune, trouve le principe concerné.
@@ Un : tous les tests passent, donc il n'y a plus de défaut. Deux : deux modules sur trente causent la plupart des incidents. Trois : la même suite n'a rien trouvé depuis un an. Quatre : on a livré la spécification, et personne ne s'en sert.
@@ Mets la vidéo en pause, écris tes quatre réponses, puis reviens pour la correction.

=== tableau | Correction de l'exercice
| Phrase | Principe |
|---|---|
| 1 | Présence de défauts, pas absence |
| 2 | Regroupement des défauts |
| 3 | Les tests s'usent |
| 4 | L'illusion de l'absence de défauts |
@@[1,2] La phrase un contredit le premier principe. Des tests qui passent donnent confiance, ils ne prouvent pas la perfection. La phrase deux illustre le regroupement des défauts. On concentre l'effort sur ces deux modules, sans abandonner les autres.
@@[3,4] La phrase trois parle de tests usés. On ajoute de nouvelles données et de nouveaux scénarios. La phrase quatre est le piège classique. On pense au premier principe, mais le problème n'est pas un défaut caché : c'est un produit conforme et inutile. C'est donc le septième.

=== points | À retenir
- 40 questions, 26 points, 60 minutes, et jamais de réponse vide
- Vérification : les exigences. Validation : le besoin
- Erreur chez l'humain, défaut dans le produit, défaillance à l'usage
- Sept principes à reconnaître dans une histoire
@@ Résumons. L'examen compte quarante questions, il en faut vingt-six justes en une heure, et tu réponds à tout.
@@ Vérifier, c'est comparer le produit aux exigences écrites. Valider, c'est le comparer au besoin réel des personnes qui vont s'en servir.
@@ Une personne fait une erreur. L'erreur laisse un défaut dans le produit. Le défaut, une fois exécuté, peut provoquer une défaillance. Le test montre, le débogage corrige.
@@ Enfin, relis les sept principes et trouve un exemple personnel pour chacun. Dans le prochain module, nous verrons comment s'organise le travail : les activités de test, ce qu'elles produisent, et qui fait quoi. À tout de suite.
