# 2. Le processus de test, ses produits et ses rôles
> Savoir nommer chaque activité de test, ce qu'elle produit, qui la porte et à quoi sert la traçabilité.

=== titre | Le processus de test
Activités, testware, traçabilité, rôles et indépendance
@@ Ici Idriss Kriouile, Tech Lead Automation et QA. Dans le premier module, nous avons vu pourquoi on teste. Voyons maintenant comment le travail s'organise, de la première réunion jusqu'au bilan. À la fin, tu sauras ranger n'importe quelle tâche dans la bonne activité.

=== comparaison | Test et assurance qualité
## Test
- Regarde le produit
- Approche corrective
- Cherche des défauts
## Assurance qualité
- Regarde le processus
- Approche préventive
- Améliore la façon de travailler
@@ Commençons par une confusion de tous les jours. En entreprise, on appelle souvent équipe QA l'équipe qui teste. À l'examen, les deux mots n'ont pas le même sens.
@@[g] Le test est une forme de contrôle qualité. Il s'intéresse au produit, et il est correctif : on trouve des défauts, puis on les corrige.
@@[d] L'assurance qualité, que l'on abrège en QA, s'intéresse au processus. Elle est préventive : si on travaille bien, le produit a plus de chances d'être bon.
@@ Les deux utilisent les résultats de test. Le test s'en sert pour corriger le produit. L'assurance qualité s'en sert pour savoir si le processus fonctionne.

=== schema | Les activités du processus de test
```mermaid
flowchart LR
  P["Planification"] --> A["Analyse"]
  A --> C["Conception"]
  C --> I["Implémentation"]
  I --> E["Exécution"]
  E --> K["Clôture"]
  S["Pilotage et contrôle"] -.-> A
  S -.-> C
  S -.-> I
  S -.-> E
```
@@[P] Le programme décrit sept groupes d'activités. Apprends-les dans l'ordre. La planification fixe les objectifs et choisit l'approche. On écrit pourquoi on teste, quoi, avec qui et jusqu'à quand.
@@[S] Le pilotage et le contrôle durent tout le temps. Piloter, c'est mesurer. Contrôler, c'est décider et agir quand la mesure s'écarte du plan.
@@[A,C,I,E] L'analyse répond à la question : quoi tester ? La conception répond à la question : comment tester ? L'implémentation prépare tout ce qu'il faut pour jouer les tests. L'exécution les joue et compare le résultat obtenu au résultat attendu.
@@[K] La clôture arrive à un jalon, par exemple une livraison. On archive ce qui est utile et on tire les leçons. Ce dessin paraît très droit. En réalité, ces activités se répètent et se chevauchent, surtout dans une équipe agile.

=== points | Trois mots à ne pas confondre
- Base de test : la source qui dit ce que le système doit faire
- Condition de test : un aspect testable
- Cas de test : préconditions, entrées, actions, résultats attendus
@@ Trois termes reviennent sans arrêt. Prenons-les avec le même exemple, la remise à partir de mille dirhams. La base de test est la source d'information. Ici, c'est l'exigence qui décrit la remise. Cela peut aussi être une story, un schéma de conception, ou même le code.
@@ La condition de test est un aspect que l'on peut tester. Par exemple : la remise s'applique à partir de mille dirhams. Il n'y a pas encore de valeurs ni d'étapes.
@@ Le cas de test est précis. Un client premium est connecté, il ajoute un article à mille dirhams, et le total attendu est de neuf cents dirhams.

=== tableau | Ce que produit chaque activité
| Activité | Produit de travail |
|---|---|
| Planification | plan de test, registre des risques |
| Pilotage | rapports d'avancement |
| Analyse | conditions de test |
| Conception | cas de test, chartes |
| Implémentation | scripts, données, suites |
| Exécution | journaux, rapports de défaut |
| Clôture | rapport de clôture |
@@ Tout ce que l'on fabrique pour tester s'appelle le testware. L'examen aime demander quelle activité produit quoi. Parcourons la liste.
@@[1,2] La planification donne le plan de test et le registre des risques. Le pilotage donne les rapports d'avancement et les consignes de contrôle.
@@[3,4] L'analyse donne des conditions de test, avec leurs priorités. La conception les transforme en cas de test, et en chartes pour le test exploratoire.
@@[5,6,7] L'implémentation fabrique le concret : les scripts, les données, les suites, le calendrier d'exécution et l'environnement prêt à servir. L'exécution laisse des journaux et des rapports de défaut. La clôture laisse un rapport de clôture et des actions d'amélioration.

=== points | Le piège : analyse, conception, implémentation
- Trouver ce qu'il faut couvrir : analyse
- Choisir les valeurs et le résultat attendu : conception
- Dire quelles données il faudra : conception
- Fabriquer les données et l'environnement : implémentation
@@ Voici l'erreur la plus fréquente sur ce chapitre. Elle porte sur trois activités voisines. Quand tu lis une exigence et que tu notes ce qui mérite un test, tu fais de l'analyse. Tu peux déjà y trouver des défauts, par exemple une phrase ambiguë.
@@ Quand tu décides de tester neuf cent quatre-vingt-dix-neuf et mille, avec un résultat attendu pour chacun, tu conçois.
@@ Quand tu écris qu'il faudra dix clients premium, tu définis un besoin. C'est encore de la conception.
@@ Quand tu crées vraiment ces dix clients dans la base, tu implémentes. Définir, c'est concevoir. Fabriquer, c'est implémenter.

=== quiz | Quelle activité ?
Une testeuse regroupe des scripts en suites et vérifie que l'environnement répond. Que fait-elle ?
A. Conception
B. Implémentation
C. Exécution
D. Pilotage
Réponse : B
@@ Question. Une testeuse regroupe des scripts en suites et vérifie que l'environnement répond. Que fait-elle : de la conception, de l'implémentation, de l'exécution ou du pilotage ?
@@ Prends quelques secondes. Demande-toi si elle définit, si elle fabrique, ou si elle joue les tests.
@@ La bonne réponse est la B, l'implémentation. Elle prépare le nécessaire pour exécuter. La conception est déjà finie, puisque les scripts existent. L'exécution n'a pas commencé. Et elle ne compare rien au plan, ce n'est donc pas du pilotage.

=== schema | La chaîne de traçabilité
```mermaid
flowchart LR
  X["Exigence"] <--> C["Condition"]
  C <--> T["Cas de test"]
  T <--> R["Résultat"]
  R <--> D["Défaut"]
  Q["Risque"] <--> T
```
@@[X,C,T] La traçabilité, ce sont les liens entre ces éléments. Ils se lisent dans les deux sens. De l'exigence vers les cas, tu vois si chaque exigence est couverte par au moins un test. C'est la mesure de couverture la plus demandée.
@@[Q,T,R] Du résultat vers les risques, tu vois quels risques restent sans test réussi. C'est le risque résiduel, celui qui reste après les tests.
@@[R,D] Et d'un défaut vers l'exigence, tu peux dire à un responsable quelle fonction est touchée, sans parler de numéro de script.

=== points | Étude de cas : la TVA change
- 400 cas de test, livraison dans deux jours
- Avec traçabilité : filtrer les cas liés à la règle
- Sans traçabilité : chercher à la main ou tout rejouer
- La traçabilité aide aussi l'audit et les rapports
@@ Un cas d'école. Une règle de TVA change deux jours avant la livraison, et tu as quatre cents cas de test. Que fais-tu ?
@@ Quatre cents cas en deux jours, c'est peut-être impossible. La bonne question devient : lesquels sont touchés par ce changement ?
@@ Avec des liens à jour, tu pars de l'exigence sur la TVA et tu obtiens la liste, par exemple trente cas. Tu les mets à jour, tu les rejoues, et tu annonces un périmètre clair.
@@ Sans liens, tu cherches le mot TVA dans quatre cents titres et tu espères ne rien oublier. L'analyse d'impact devient une devinette.
@@ Les mêmes liens servent le jour d'un audit, et ils rendent tes rapports compréhensibles pour des personnes qui ne sont pas testeurs.

=== points | Le contexte change tout
- Le métier : une banque n'a pas les contraintes d'un jeu
- L'équipe : ses compétences et sa disponibilité
- Le projet : délai, budget, taille
- Le cycle de vie et les outils en place
@@ Existe-t-il un processus de test idéal ? Non. Il s'adapte au contexte, et voici ce qui le fait changer. Le métier d'abord. Une banque doit garder des preuves et respecter des règles. Un petit jeu peut se contenter de notes légères.
@@ L'équipe ensuite. Si personne ne sait automatiser, promettre mille tests automatisés n'est pas sérieux.
@@ Le projet impose un délai et un budget, donc une couverture réaliste.
@@ Enfin, le cycle de vie fixe le rythme, et les outils facilitent ou limitent ce que l'on peut faire.

=== comparaison | Deux rôles, pas deux postes
## Gestion des tests
- Planification
- Pilotage et contrôle
- Clôture
## Testeur
- Analyse et conception
- Implémentation
- Exécution
@@[g] Qui fait tout cela ? Le programme décrit deux rôles principaux. Le rôle de gestion des tests porte la responsabilité globale : le processus, l'équipe et les décisions. Il se concentre sur la planification, le pilotage, le contrôle et la clôture.
@@[d] Le rôle de testeur porte la partie technique : analyser, concevoir, implémenter et exécuter. Ce sont des rôles, pas des métiers sur une carte de visite. Une même personne peut tenir les deux. Dans une équipe agile, une partie de la gestion est souvent faite par toute l'équipe.

=== points | Les compétences qui comptent
- Connaître le test, la technique et le métier
- Être rigoureux, curieux et attentif aux détails
- Penser de façon critique et analytique
- Communiquer une mauvaise nouvelle avec des faits
@@ Quelles compétences demande ce métier ? Pas seulement de la technique. Il faut connaître les techniques de test, les outils, et le domaine métier, pour comprendre ce qui est grave pour l'utilisateur.
@@ Il faut de la rigueur et de la curiosité, car les défauts difficiles se cachent dans un détail que les autres ont trouvé normal.
@@ Il faut un esprit critique, y compris envers soi. Une donnée de test fausse peut accuser un code juste.
@@ Et il faut savoir parler. Le biais de confirmation nous pousse à rejeter une information qui contredit ce que l'on croit. Dis donc : le total affiche mille au lieu de neuf cents. Ne dis jamais : ton code est faux.

=== points | L'approche équipe entière
- Elle vient de l'Extreme Programming
- Toute personne compétente peut faire toute tâche
- Chacun est responsable de la qualité
- Elle ne convient pas à tous les contextes
@@ Passons à l'équipe. Le programme décrit une approche appelée équipe entière. Elle vient de l'Extreme Programming, une méthode agile. Testeurs, développeurs et représentants du métier travaillent ensemble, souvent au même endroit.
@@ Quelqu'un qui a les compétences pour une tâche peut la prendre, même si ce n'est pas son titre.
@@ La qualité n'est pas le problème du testeur seul. Il aide le métier à écrire des tests d'acceptation, et il aide les développeurs à choisir une stratégie d'automatisation.
@@ Mais quand la sécurité des personnes est en jeu, on peut exiger des testeurs plus éloignés de l'équipe. Cela nous mène à l'indépendance.

=== schema | Les niveaux d'indépendance
```mermaid
flowchart LR
  A["L'auteur"] --> B["Un collègue de l'équipe"]
  B --> C["Un testeur hors de l'équipe"]
  C --> D["Un testeur hors de l'organisation"]
```
@@[A] L'indépendance, c'est la distance entre celui qui a fait le produit et celui qui le teste. Niveau zéro : l'auteur teste son propre travail. Il connaît bien le code, mais il partage ses propres suppositions.
@@[B,C,D] Ensuite viennent un collègue de la même équipe, puis un testeur d'une autre équipe de la même organisation. Au plus haut, un testeur d'une autre organisation.
@@ Souvent, on combine. Les développeurs testent leurs composants, une équipe de test fait le test système, et les utilisateurs font l'acceptation.

=== comparaison | Gains et prix de l'indépendance
## Gains
- D'autres défauts sont vus
- Les hypothèses sont contestées
## Prix
- Isolement de l'équipe
- Relation parfois tendue
- Développeurs moins responsables
- Risque de goulot
@@[g] Plus d'indépendance n'est pas toujours mieux. Pèse les deux côtés. Un regard extérieur reconnaît d'autres défauts que l'auteur. Il peut aussi contester ce que tout le monde tenait pour évident.
@@[d] En échange, les testeurs peuvent être isolés, mal informés, vus comme un obstacle ou comme un goulot. Et les développeurs peuvent se dire que la qualité n'est plus leur affaire.

=== exercice | Range ces quatre tâches
- 1. Archiver les scripts utiles après la livraison
- 2. Lister les fonctions testables d'une story
- 3. Demander un testeur de plus à cause d'un retard
- 4. Comparer le résultat obtenu au résultat attendu
@@ Un exercice pour ancrer tout cela. Donne l'activité de test qui correspond à chaque tâche.
@@ Un : archiver les scripts utiles après la livraison. Deux : lister les fonctions testables d'une story. Trois : demander un testeur de plus à cause d'un retard. Quatre : comparer le résultat obtenu au résultat attendu.
@@ Mets la vidéo en pause, réponds sur papier, puis continue.

=== tableau | Correction de l'exercice
| Tâche | Activité |
|---|---|
| 1. Archiver | Clôture |
| 2. Lister le testable | Analyse |
| 3. Demander du renfort | Contrôle |
| 4. Comparer | Exécution |
@@[1,2] Archiver le testware utile se fait à la clôture, avec le bilan et les leçons. Chercher ce qui est testable, c'est répondre au quoi. C'est donc de l'analyse.
@@[3,4] Constater le retard serait du pilotage. Demander un renfort est une décision, donc du contrôle. Cette nuance tombe souvent. Comparer l'obtenu et l'attendu fait partie de l'exécution, avec l'écriture du journal de test.

=== points | À retenir
- QA : le processus. Test : le produit
- Analyse : quoi. Conception : comment. Implémentation : préparer
- La traçabilité sert la couverture, l'impact et l'audit
- Des rôles à partager, une indépendance à doser
@@ On résume. L'assurance qualité améliore le processus, le test examine le produit.
@@ L'analyse dit quoi, la conception dit comment, l'implémentation prépare, et l'exécution joue.
@@ La traçabilité relie exigences, risques, cas, résultats et défauts. Sans elle, tu ne peux pas dire ce qui est couvert.
@@ Et retiens que les rôles se partagent, et que l'indépendance se dose selon le risque. Dans le module suivant, nous placerons ces activités dans le cycle de vie du logiciel : cycle en V, agile, DevOps, niveaux et types de test.
