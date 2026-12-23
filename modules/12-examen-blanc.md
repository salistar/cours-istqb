# 12. Examen blanc et méthode
> S'entraîner sur des questions inventées, gérer ses soixante minutes et bâtir un plan de révision réaliste.

=== titre | Examen blanc et méthode
Des questions inventées, une méthode, un plan
@@ Ici Idriss Kriouile, Tech Lead Automation et QA. Voici le dernier module. Nous allons répondre ensemble à dix questions d'entraînement, une par idée importante. Je les ai inventées pour ce cours, elles ne viennent d'aucun examen réel. Mais d'abord, parlons de méthode.

=== tableau | Gérer soixante minutes
| Niveau | Questions | Temps conseillé |
|---|---|---|
| K1 | 8 | 1 minute |
| K2 | 24 | 1 minute |
| K3 | 8 | 3 minutes |
| Total | 40 | 56 minutes |
@@[1,2] Quarante questions en soixante minutes, cela paraît confortable. Faisons le compte. Trente-deux questions de connaissance et de compréhension, à une minute chacune : trente-deux minutes.
@@[3,4] Huit questions d'application, à trois minutes : vingt-quatre minutes. Total : cinquante-six. Il reste seulement quatre minutes de marge. Les calculs se paient donc avec la vitesse sur les définitions. Voilà pourquoi il faut connaître le vocabulaire sans hésiter.

=== schema | Faire deux passages
```mermaid
flowchart LR
  A["Lire la question"] --> B{"Sûr en 1 minute ?"}
  B -->|"oui"| C["Répondre"]
  B -->|"non"| D["Réponse provisoire et marque"]
  C --> E["Suivante"]
  D --> E
  E --> F["Second passage"]
```
@@[A,B,C] Je te conseille de faire deux passages. Au premier, tu lis chaque question une fois, avec soin. Si tu es sûr, tu réponds et tu avances.
@@[D] Sinon, tu mets une réponse provisoire, la moins mauvaise, et tu marques la question. Ainsi, même si le temps manque, rien n'est vide.
@@[F] Au second passage, tu reviens sur les questions marquées, avec l'esprit plus calme. Ne change une réponse que si tu as trouvé une vraie raison.

=== points | Lire une question sans tomber dans le piège
- Repérer NE PAS, LE PLUS, LE MOINS, DEUX
- Répondre selon le syllabus, pas selon ton entreprise
- Éliminer les mots trop forts : toujours, jamais, prouve
- Chercher les réponses qui mélangent deux définitions
@@ Beaucoup d'erreurs viennent de la lecture, pas du manque de connaissances. Voici quatre réflexes. Repère les mots importants. Une question peut demander ce qui n'est pas un objectif. Lue trop vite, elle te fait choisir l'inverse.
@@ Réponds selon le syllabus. Ton entreprise appelle peut-être régression ce que le programme appelle confirmation. Ce jour-là, le programme a raison.
@@ Méfie-toi des mots absolus. Une réponse qui prouve l'absence de défauts est presque toujours fausse.
@@ Enfin, une mauvaise réponse est souvent une phrase vraie, mais pour un autre terme. Demande-toi de quel mot elle parle vraiment.

=== quiz | Question 1 : fondamentaux
Une exigence contient « 30 jours » au lieu de « 60 jours », car l'analyste a mal lu la loi. Que sont ces « 30 jours » ?
A. Une erreur
B. Un défaut
C. Une défaillance
D. Une cause racine
Réponse : B
@@ Première question. Une exigence contient trente jours au lieu de soixante, parce que l'analyste a mal lu la loi. Que représentent ces trente jours dans l'exigence : une erreur, un défaut, une défaillance ou une cause racine ?
@@ Demande-toi où se trouve ce texte.
@@ Réponse B, un défaut. Il est dans un produit de travail, et un document compte autant que du code. L'erreur, c'est la mauvaise lecture. La défaillance viendrait plus tard, par exemple une pénalité envoyée trop tôt. La cause racine expliquerait pourquoi il a mal lu.

=== quiz | Question 2 : cycle de vie
Un défaut d'export est corrigé. Le testeur rejoue le cas qui échouait, puis dix cas d'import non modifiés. Que fait-il ?
A. Seulement de la régression
B. Seulement de la confirmation
C. Une confirmation, puis de la régression
D. Une régression, puis de la confirmation
Réponse : C
@@ Deuxième question. Un défaut sur l'export est corrigé. Le testeur rejoue le cas qui avait échoué, puis dix cas sur l'import, qui n'a pas été modifié. Que fait-il, et dans quel ordre ?
@@ Sépare les deux moments, et nomme chacun.
@@ Réponse C. Rejouer ce qui avait échoué, c'est la confirmation. Vérifier que le reste marche toujours, c'est la régression. La D inverse les deux mots. A et B oublient l'une des deux étapes.

=== quiz | Question 3 : test statique
Qui mène un walkthrough ?
A. L'auteur
B. Le manager
C. Un modérateur obligatoirement extérieur
D. Le scribe
Réponse : A
@@ Troisième question, de pure mémoire. Qui mène un walkthrough : l'auteur, le manager, un modérateur obligatoirement extérieur, ou le scribe ?
@@ Réponds vite, c'est une question de niveau un.
@@ Réponse A, l'auteur, qui fait parcourir son travail au groupe. Le manager décide de ce qui est relu et donne les moyens. Le modérateur dirige plutôt une revue technique. Le scribe prend les notes. Et souviens-toi : dans une inspection, au contraire, l'auteur ne mène pas.

=== points | Pause : noter la cause de ses erreurs
- Mot inconnu : faire une fiche
- Question mal lue : ralentir, souligner
- Calcul faux : refaire l'exercice le lendemain
- Hésitation entre deux réponses : comparer les deux termes
@@ Avant les calculs, une habitude à prendre. Quand tu te trompes, ne regarde pas seulement la bonne réponse. Cherche pourquoi tu t'es trompé. Si tu ne connaissais pas le mot, écris une fiche avec la définition et un exemple à toi.
@@ Si tu as mal lu, le remède n'est pas de réviser. C'est de ralentir et de souligner.
@@ Si le calcul est faux, refais le même exercice demain, sans aide.
@@ Et si tu hésitais entre deux réponses, écris côte à côte les deux termes, avec leur différence en une phrase. Par exemple : confirmation, l'ancien échec. Régression, tout le reste.

=== quiz | Question 4 : valeurs limites
Un mot de passe est accepté de 8 à 20 caractères. On a testé 7, 8, 20 et 21. Que faut-il ajouter pour 100 % à 3 valeurs ?
A. 9 et 19
B. 6 et 22
C. 6, 9, 19 et 22
D. 6, 14 et 22
Réponse : C
@@ Quatrième question, et la première avec un calcul. Un mot de passe est accepté de huit à vingt caractères. On a déjà testé sept, huit, vingt et vingt et un. Que faut-il ajouter pour couvrir la version à trois valeurs ?
@@ Liste les quatre limites, puis les deux voisines de chacune, et retire ce qui est déjà testé.
@@ Réponse C. Les limites sont sept, huit, vingt et vingt et un. Leurs voisines ajoutent six, neuf, dix-neuf et vingt-deux. La A oublie que sept et vingt et un sont aussi des limites. La B oublie les voisines du côté valide. Dans la D, quatorze n'est au bord de rien.

=== quiz | Question 5 : table de décision
Une table a 4 conditions vrai ou faux. 4 combinaisons sont impossibles. L'équipe en a testé 9 possibles. Couverture ?
A. 56 %
B. 75 %
C. 69 %
D. 100 %
Réponse : B
@@ Cinquième question. Une table a quatre conditions, vrai ou faux. Quatre combinaisons sont impossibles. L'équipe a exercé neuf colonnes possibles. Quelle est la couverture ?
@@ Compte toutes les colonnes, retire les impossibles, puis divise.
@@ Réponse B. Quatre conditions donnent seize colonnes. On retire quatre, il en reste douze. Neuf sur douze, soixante-quinze pour cent. La réponse A divise par seize, sans retirer les colonnes impossibles. C'est l'erreur que l'énoncé cherche à provoquer.

=== quiz | Question 6 : transitions d'état
Une lampe : Éteinte vers Allumée, Allumée vers Éteinte, Allumée vers Veille, Veille vers Allumée. Combien de tests au minimum pour les transitions valides ?
A. 1
B. 2
C. 3
D. 4
Réponse : A
@@ Sixième question. Une lampe peut passer d'éteinte à allumée, d'allumée à éteinte, d'allumée à veille, et de veille à allumée. Chaque test commence éteint. Combien de tests faut-il au minimum pour couvrir les transitions valides ?
@@ Essaie de suivre toutes les flèches sans lever ton crayon.
@@ Réponse A, un seul. On allume, on attend la veille, on bouge pour rallumer, puis on éteint. Les quatre flèches y sont. Répondre quatre, c'est croire qu'il faut un test par flèche. Rien n'interdit d'enchaîner.

=== quiz | Question 7 : boîte blanche
Des tests atteignent 100 % des instructions. Que peut-on conclure ?
A. 100 % des branches sont couvertes
B. Il n'y a plus de défaut
C. Toutes les exigences sont testées
D. Une branche peut encore manquer
Réponse : D
@@ Septième question. Des tests atteignent cent pour cent des instructions. Que peut-on conclure ? Toutes les branches sont couvertes, il n'y a plus de défaut, toutes les exigences sont testées, ou une branche peut encore manquer ?
@@ Repense à notre client premium du module sept.
@@ Réponse D. Un si sans sinon peut avoir son côté faux jamais emprunté, alors que toutes les lignes ont été exécutées. La A inverse la garantie. La B contredit le premier principe. La C oublie qu'une exigence non codée ne se voit pas dans le code.

=== quiz | Question bonus : ATDD
Story : prolonger un prêt. Critères : une seule prolongation, interdite si le livre est réservé. Quel test négatif convient ?
A. Prolonger une première fois un livre libre
B. Payer une amende par carte
C. Prolonger un livre réservé par un autre
D. Chercher un livre par auteur
Réponse : C
@@ Une question bonus, sur l'ATDD. Une story permet de prolonger un prêt à la bibliothèque. Une seule prolongation est possible, et elle est interdite si le livre est réservé par un autre lecteur. Quel test est négatif, et conforme à cette story ?
@@ Deux conditions à la fois : le test doit être négatif, et rester dans la story.
@@ Réponse C : on tente l'action, et un refus est attendu. La A est conforme, mais positive. La B et la D sortent de la story, même si ces fonctions existent dans l'application.

=== quiz | Question 8 : estimation
Optimiste 6 heures, probable 9 heures, pessimiste 24 heures. Quelle estimation à trois points ?
A. 13 heures, écart 3
B. 11 heures, écart 3
C. 9 heures, écart 3
D. 11 heures, écart 18
Réponse : B
@@ Huitième question. Optimiste six heures, probable neuf heures, pessimiste vingt-quatre heures. Quelle est l'estimation à trois points, avec son écart ?
@@ Pose l'addition sur ta feuille : l'optimiste, quatre fois la probable, la pessimiste.
@@ Réponse B. Six plus trente-six plus vingt-quatre font soixante-six. Divisé par six, onze heures. L'écart vaut dix-huit divisé par six, donc trois. La A est la moyenne simple. La C garde la valeur probable. La D oublie de diviser l'écart.

=== quiz | Question 9 : ordre des tests
T1 priorité 2. T2 priorité 1, dépend de T3. T3 priorité 3. T4 priorité 1. Quel ordre ?
A. T2, T4, T1, T3
B. T4, T1, T3, T2
C. T4, T3, T2, T1
D. T1, T2, T3, T4
Réponse : C
@@ Neuvième question. Le test un a la priorité deux. Le test deux a la priorité un, mais dépend du test trois. Le test trois a la priorité trois. Le test quatre a la priorité un. On veut finir les plus prioritaires au plus tôt. Quel ordre ?
@@ Place d'abord les priorités un, puis ajoute ce dont elles ont besoin.
@@ Réponse C : quatre, trois, deux, un. Le quatre est libre. Le trois passe avant le deux, puisqu'il le débloque. La A et la D jouent le deux avant le trois, c'est impossible. La B est possible, mais elle retarde le deux pour un test moins prioritaire.

=== quiz | Question 10 : outils
Lequel est un risque de l'automatisation des tests ?
A. Un retour plus rapide
B. Une meilleure répétabilité
C. Des mesures plus objectives
D. Un effort d'entretien sous-estimé
Réponse : D
@@ Dixième et dernière question. Lequel est un risque de l'automatisation : un retour plus rapide, une meilleure répétabilité, des mesures plus objectives, ou un effort d'entretien sous-estimé ?
@@ Lis bien le mot risque.
@@ Réponse D. Les trois autres sont des bénéfices. Ce sont des phrases vraies, mais elles répondent à une autre question. Voilà exactement le piège dont nous parlions au début.

=== tableau | Lire ton résultat à un examen blanc
| Score sur 40 | Ce que cela suggère |
|---|---|
| 34 à 40 | bonne marge, tu peux t'inscrire |
| 26 à 33 | au-dessus du seuil, mais fragile |
| 0 à 25 | reprendre les chapitres faibles |
@@ Dix questions ne suffisent pas pour te juger. Fais ensuite des examens complets de quarante questions. L'ISTQB en publie des exemples gratuits. Voici comment lire ton score. Seul le seuil de vingt-six est officiel, les tranches sont un conseil.
@@[1,2] À partir de trente-quatre, tu as de la marge pour le stress du jour. Entre vingt-six et trente-trois, travaille encore tes deux chapitres les plus faibles.
@@[3] En dessous, ne te décourage pas. Reprends les modules, refais les calculs, et attends un peu avant de payer l'inscription.

=== schema | Un plan de trois semaines
```mermaid
flowchart LR
  A["Semaine 1 : chapitres 1 à 3"] --> B["Semaine 2 : techniques et gestion"]
  B --> C["Semaine 3 : examens blancs"]
  C --> D["Veille : fiches et repos"]
```
@@[A] Et maintenant, que faire ? Voici un plan possible, avec une heure par jour. La première semaine, revois les modules un à quatre, et lis les chapitres correspondants du syllabus officiel.
@@[B] La deuxième, refais tous les calculs des modules cinq à onze, sans regarder la correction. Fais aussi les quatre TP.
@@[C,D] La troisième, passe des examens complets, en temps réel. Pour chaque erreur, note sa cause : mot inconnu, mauvaise lecture ou calcul faux. La veille, relis seulement tes fiches, vérifie ta pièce d'identité et le lieu ou la connexion, puis dors.

=== points | Pour finir
- Tu connais le vocabulaire commun du métier
- Tu sais concevoir des tests et calculer une couverture
- Tu sais parler de risque à un responsable
- La suite : pratiquer sur un vrai produit
@@ Nous arrivons au bout. Mesure le chemin parcouru en douze modules. Tu peux parler avec n'importe quel testeur, car vous avez maintenant les mêmes mots.
@@ Tu sais trouver peu de tests, mais les bons, et tu sais dire ce qu'ils couvrent.
@@ Tu sais expliquer à un responsable pourquoi on teste ceci avant cela, avec une probabilité, un impact et une estimation.
@@ La certification est un bon début, pas une fin. Choisis une application que tu utilises, trace ses partitions, dessine ses états, écris trois rapports de défaut. Merci d'avoir suivi ce cours, bonne chance pour l'examen, et à bientôt dans un prochain cours.
