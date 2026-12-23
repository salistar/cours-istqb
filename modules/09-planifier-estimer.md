# 9. Planifier, estimer et ordonner les tests
> Lire un plan de test, estimer un effort avec quatre méthodes et choisir l'ordre d'exécution, calculs à l'appui.

=== titre | Planifier, estimer, ordonner
Plan de test, critères, estimation, priorités, pyramide et quadrants
@@ Ici Idriss Kriouile, Tech Lead Automation et QA. Combien de temps faut-il pour tester ? Par quoi commence-t-on ? Et quand peut-on s'arrêter ? Un responsable te posera ces trois questions. Ce module te donne des réponses calculées, et prépare le chapitre cinq, qui vaut neuf points.

=== definition | Le plan de test
Plan de test
Document qui décrit les objectifs, les ressources et les processus d'un projet de test.
Exemple : deux pages pour une version, avec le périmètre, les risques et les critères de sortie.
@@ Un plan de test est d'abord une occasion de réfléchir. Qu'est-ce qu'on teste, qu'est-ce qu'on ne teste pas, et pourquoi ?
@@ C'est aussi un outil de communication. Il montre à tout le monde l'approche choisie, et il explique les écarts avec la politique de test de l'entreprise.
@@ La longueur n'est pas un signe de qualité. Un plan de deux pages que chacun a lu vaut mieux qu'un document de soixante pages que personne n'ouvre.

=== points | Ce que contient un plan
- Contexte : périmètre, objectifs, base de test
- Hypothèses, contraintes et parties prenantes
- Risques du projet et du produit
- Approche : niveaux, types, techniques, environnement
- Budget et calendrier
@@ Que trouve-t-on dans un plan ? Retiens cinq blocs plutôt qu'une longue liste. Le contexte dit ce que l'on teste et à partir de quels documents.
@@ Les hypothèses méritent d'être écrites. Par exemple : l'environnement sera prêt lundi. Si c'est faux, tout le calendrier bouge, et personne ne sera surpris.
@@ Les risques guident les choix. Nous les étudierons dans le prochain module.
@@ L'approche décrit comment on teste, avec quelles données, quelle indépendance et quels critères d'entrée et de sortie.
@@ Et le calendrier indique qui fait quoi, et quand. Prévois un peu de marge pour rejouer les tests après les corrections.

=== comparaison | Le testeur dans la planification agile
## Planifier la version
- Aider à écrire des stories testables
- Participer à l'analyse des risques
- Estimer l'effort global
## Planifier l'itération
- Juger la testabilité de chaque story
- La découper en tâches de test
- Estimer ces tâches
@@[g] En agile, on planifie à deux échelles, et le testeur apporte quelque chose aux deux. Pour une version de plusieurs mois, il aide à écrire des stories et des critères testables, il signale les risques et il donne un ordre de grandeur de l'effort.
@@[d] Pour une itération de deux semaines, il entre dans le détail. Quelles données faut-il ? Quels aspects non fonctionnels ? Combien d'heures pour chaque tâche ?

=== comparaison | Critères d'entrée et de sortie
## Entrée : peut-on commencer ?
- Environnement disponible
- Données prêtes
- Tests de fumée réussis
- Agile : Definition of Ready
## Sortie : a-t-on fini ?
- Couverture atteinte
- Défauts restants acceptables
- Tests prévus exécutés
- Agile : Definition of Done
@@[g] Deux listes reviennent à l'examen, et elles sont faciles à mélanger. Les critères d'entrée évitent de commencer trop tôt. Un test de fumée est un contrôle rapide des fonctions vitales. S'il échoue, il est inutile de lancer trois jours de tests. En agile, on parle de Definition of Ready.
@@[d] Les critères de sortie évitent de s'arrêter au hasard. En agile, on parle de Definition of Done. Et si le budget est épuisé avant la fin ? On peut s'arrêter, à une condition : les parties prenantes ont examiné les risques restants, et elles les acceptent.

=== schema | Quatre façons d'estimer
```mermaid
flowchart TD
  E["Estimer l'effort"] --> M["À partir de mesures"]
  E --> X["À partir d'experts"]
  M --> R["Ratios"]
  M --> P["Extrapolation"]
  X --> D["Wideband Delphi"]
  X --> T["Trois points"]
```
@@[M,R,P] Une estimation est une prévision avec une erreur possible. Le programme cite quatre techniques, en deux groupes. Le premier groupe utilise des mesures. Les ratios viennent des anciens projets. L'extrapolation vient du projet en cours.
@@[X,D,T] Le second groupe utilise l'avis de personnes expérimentées. Wideband Delphi cherche un accord. L'estimation à trois points tient compte de l'incertitude.
@@ Dans tous les cas, découpe le travail. Dix petites tâches s'estiment mieux qu'une seule grosse. Voyons maintenant les calculs, un par un.

=== points | Ratios et extrapolation
- Ancien projet : 5 jours de code pour 2 jours de test
- Nouveau projet : 250 jours de code
- 250 x 2 / 5 = 100 jours de test
- Extrapolation : (32 + 36 + 40) / 3 = 36 heures
@@ Commençons par les deux calculs simples. Dans l'ancien projet, pour cinq jours de développement, il a fallu deux jours de test. Le ratio est de cinq pour deux.
@@ Le nouveau projet demande deux cent cinquante jours de développement. On suppose que les deux projets se ressemblent, sinon le ratio ne vaut rien.
@@ Deux cent cinquante divisé par cinq donne cinquante. Fois deux, cela fait cent jours de test. Vérifie le sens : on doit trouver moins que le développement.
@@ L'extrapolation regarde les dernières itérations. Trente-deux, trente-six et quarante heures de test. La moyenne donne trente-six heures pour la prochaine. Mais regarde la tendance : elle monte de quatre heures à chaque fois. Dis-le quand tu annonces ton chiffre.

=== points | Wideband Delphi et Planning Poker
- Chacun estime seul
- On compare et on explique les écarts
- On estime de nouveau, jusqu'à un accord
- Planning Poker : la même idée, avec des cartes
@@ Troisième technique, Wideband Delphi. Elle s'appuie sur un groupe d'experts. Chaque personne estime d'abord seule. C'est essentiel, sinon tout le monde s'aligne sur le premier qui parle, ou sur le chef.
@@ On montre ensuite les chiffres. L'une dit trois jours, l'autre dit dix. On leur demande d'expliquer. Souvent, l'un des deux a vu une difficulté que l'autre ignorait.
@@ On recommence, et les chiffres se rapprochent. On s'arrête quand le groupe est d'accord sur une valeur qu'il peut défendre.
@@ Le Planning Poker, courant en agile, en est une variante. Les cartes sont retournées en même temps, pour protéger l'indépendance de chacun.

=== points | L'estimation à trois points
- a : optimiste. m : la plus probable. b : pessimiste
- E = (a + 4m + b) / 6
- Écart = (b - a) / 6
- 8, 14 et 32 heures : E = 16, écart = 4
@@ Quatrième technique, celle que l'on te demandera sûrement de calculer. Tu demandes trois valeurs à un expert. Si tout va bien, la valeur la plus probable, et si tout va mal.
@@ On additionne l'optimiste, quatre fois la probable, et la pessimiste. Puis on divise par six. La valeur probable compte donc quatre fois plus que les autres.
@@ L'écart est la différence entre la pessimiste et l'optimiste, divisée par six.
@@ Avec huit, quatorze et trente-deux heures : huit plus cinquante-six plus trente-deux, cela fait quatre-vingt-seize. Divisé par six, on trouve seize heures. L'écart : vingt-quatre divisé par six, soit quatre. On annonce entre douze et vingt heures.

=== quiz | Trois points
Optimiste 4 jours, probable 7 jours, pessimiste 16 jours. Quelle estimation ?
A. 9 jours, écart 2
B. 8 jours, écart 2
C. 8 jours, écart 4
D. 7 jours, écart 2
Réponse : B
@@ À toi. Un expert donne quatre jours s'il est optimiste, sept jours en valeur probable, et seize jours s'il est pessimiste. Quelle est l'estimation, avec son écart ? Neuf et deux, huit et deux, huit et quatre, ou sept et deux ?
@@ Écris les deux formules, puis calcule. Commence par quatre fois sept.
@@ Réponse B. Quatre plus vingt-huit plus seize font quarante-huit, divisé par six, donc huit. L'écart vaut douze sur six, donc deux. La réponse A fait la moyenne simple des trois valeurs. La C se trompe d'écart. La D oublie les deux extrêmes.

=== points | Dans quel ordre exécuter ?
- Par le risque : le plus dangereux d'abord
- Par la couverture : le test qui couvre le plus
- Par les exigences : les plus importantes pour le métier
- Toujours : respecter les dépendances
@@ Tu as cinquante tests, et peut-être pas le temps de tout jouer. L'ordre devient une décision importante. Trois stratégies existent. Par le risque : on commence par ce qui ferait le plus de mal en cas de défaut.
@@ Par la couverture : on commence par le test qui couvre le plus d'éléments. Une variante, la couverture additionnelle, choisit ensuite celui qui ajoute le plus de nouveauté.
@@ Par les exigences : on suit les priorités données par les parties prenantes.
@@ Et une règle passe avant toutes les autres. Si un test important a besoin d'un autre test, moins important, il faut jouer ce dernier d'abord.

=== tableau | La couverture additionnelle
| Test | Exigences couvertes | Ajout au bon moment |
|---|---|---|
| T1 | 1, 2, 3, 4 | rien, en quatrième |
| T2 | 3, 4, 5, 6, 7, 8 | +6, en premier |
| T3 | 1, 2, 9 | +3, en deuxième |
| T4 | 9, 10 | +1, en troisième |
| T5 | 5, 6, 7 | rien, en dernier |
@@ Calculons un ordre par couverture additionnelle. Nous avons dix exigences et cinq tests. À chaque tour, on demande : lequel ajoute le plus d'exigences nouvelles ?
@@[2,3] Premier tour. Le test deux en couvre six, c'est le maximum. Il passe en premier. Deuxième tour. Le test trois ajoute un, deux et neuf, donc trois nouvelles. Le test un n'en ajoute que deux.
@@[4] Troisième tour. Il ne manque que la dix, et seul le test quatre la couvre. Cent pour cent en trois tests.
@@[1,5] Les deux autres n'ajoutent plus rien. On les jouera à la fin, s'il reste du temps. Au deuxième tour, le test un pouvait encore ajouter deux exigences, mais le test trois les a prises. Il faut donc recalculer à chaque tour.

=== schema | Priorités et dépendances
```mermaid
flowchart LR
  A["T5, priorité 3"] --> B["T2, priorité 1"]
  C["T4, priorité 1"]
  D["T1, priorité 2"]
  E["T3, priorité 3"]
```
@@[C] Gardons les mêmes tests, mais ordonnons-les par priorité. Un est la plus haute. La flèche indique une dépendance. Le test quatre est de priorité un et ne dépend de rien. On commence par lui.
@@[B] Le test deux est aussi de priorité un, mais il a besoin du test cinq. Peut-être que le test cinq crée le compte utilisé ensuite.
@@[A,D,E] Alors le cinq passe avant le deux, même si sa propre priorité est faible. Restent le test un, puis le test trois. L'ordre final est donc : quatre, cinq, deux, un, trois.

=== terminal | Vérifier ses calculs avec le TP
```console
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
@@[2] Le quatrième TP te fait programmer ces calculs, ou les poser dans un tableur. Voici ce qu'affiche la solution. On retrouve nos seize heures, avec quatre heures d'écart.
@@[8,9] L'ordre par couverture commence bien par les tests deux, trois et quatre. Et l'ordre par priorité respecte la dépendance entre le cinq et le deux. Les autres lignes concernent les risques et les défauts, que nous verrons au prochain module.

=== schema | La pyramide des tests
```mermaid
flowchart TD
  A["Bout en bout : peu, lents"] --- B["Intégration et services : quelques-uns"]
  B --- C["Composants : beaucoup, rapides"]
```
@@[C] Comment répartir l'effort entre les niveaux ? La pyramide des tests donne une image simple. À la base, beaucoup de petits tests de composants. Ils sont rapides, isolés, et quand l'un échoue, on sait où chercher.
@@[B,A] Au milieu, des tests d'intégration et de services, moins nombreux. Au sommet, quelques tests de bout en bout. Ils traversent toute l'application, comme un utilisateur. Ils sont lents, et leur échec est plus difficile à expliquer.
@@ Quand une équipe n'a que des tests d'interface, sa pyramide est à l'envers. La suite devient lente et fragile, et plus personne ne lui fait confiance.

=== tableau | Les quadrants de test
| Quadrant | Face | Exemples |
|---|---|---|
| Q1 | technique, soutient l'équipe | composants |
| Q2 | métier, soutient l'équipe | exemples, API, prototypes |
| Q3 | métier, critique le produit | exploratoire, acceptation |
| Q4 | technique, critique le produit | charge, sécurité, fumée |
@@ Dernier outil de ce module, les quadrants de test. Ils croisent deux questions : le test parle-t-il au métier ou à la technique ? Et soutient-il l'équipe, ou critique-t-il le produit ?
@@[1,2] Le premier est technique et soutient l'équipe. On y met les tests de composants, automatisés. Le deuxième parle au métier et soutient l'équipe. Il vérifie les critères d'acceptation.
@@[3] Le troisième parle au métier et critique le produit : exploration, facilité d'usage, acceptation par les utilisateurs. Il est souvent manuel.
@@[4] Le quatrième est technique et critique le produit : fumée, charge, sécurité. Retiens qu'un et quatre sont techniques, deux et trois sont métier.

=== exercice | Une estimation complète
- 1. a = 10, m = 13, b = 22 : estimation et écart ?
- 2. Ratio code et test de 4 pour 3, 160 jours de code ?
- 3. Itérations de 20, 26 et 23 heures : la suivante ?
@@ Trois petits calculs pour finir. Un : optimiste dix, probable treize, pessimiste vingt-deux. Deux : le ratio entre le code et le test est de quatre pour trois, et l'on prévoit cent soixante jours de code.
@@ Trois : les dernières itérations ont demandé vingt, vingt-six et vingt-trois heures. Combien pour la suivante ?
@@ Mets la vidéo en pause, et prends trois minutes, comme à l'examen.

=== points | Correction et résumé
- 1. (10 + 52 + 22) / 6 = 14, écart 2
- 2. 160 x 3 / 4 = 120 jours
- 3. (20 + 26 + 23) / 3 = 23 heures
- Entrée, sortie, estimation, ordre : décide avec des faits
@@ Premier calcul : dix plus cinquante-deux plus vingt-deux donnent quatre-vingt-quatre. Divisé par six, quatorze. L'écart vaut douze sur six, soit deux.
@@ Deuxième : cent soixante divisé par quatre donne quarante. Fois trois, cent vingt jours de test.
@@ Troisième : on additionne les trois itérations, ce qui donne soixante-neuf. Divisé par trois, on prévoit vingt-trois heures pour la suivante.
@@ Retiens l'essentiel : on commence quand les critères d'entrée sont remplis, on finit quand les critères de sortie le sont, et on ordonne selon le risque, la couverture ou les exigences. Le risque, justement, est le cœur du module suivant, avec le suivi et les rapports de défaut.
