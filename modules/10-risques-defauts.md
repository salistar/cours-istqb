# 10. Risques, suivi et gestion des défauts
> Évaluer un risque, choisir une réponse, lire des métriques sans se tromper et écrire un rapport de défaut utile.

=== titre | Risques, suivi et défauts
Décider où tester, suivre l'avancement, signaler clairement
@@ Ici Idriss Kriouile, Tech Lead Automation et QA. On ne peut pas tout tester. Alors où met-on l'effort ? Là où un problème ferait le plus mal. Ce module t'apprend à mesurer un risque, à suivre l'avancement avec des chiffres honnêtes, et à écrire un rapport de défaut que l'on a envie de corriger.

=== definition | Le risque
Risque
Événement possible dont la survenue aurait un effet négatif. On le décrit par sa probabilité et son impact.
Exemple : un client est débité deux fois au moment du paiement.
@@ Un risque n'est pas encore un problème. C'est un problème possible. On le décrit avec deux facteurs. La probabilité dit s'il a des chances d'arriver. L'impact dit ce que cela coûterait.
@@ Les deux ensemble donnent le niveau de risque. Si la probabilité est de cent pour cent, ce n'est plus un risque, c'est un fait. Et si elle est nulle, on n'en parle pas.

=== comparaison | Risque projet et risque produit
## Risque projet
- Menace le déroulement
- Retard d'un fournisseur
- Testeur absent
- Budget réduit
## Risque produit
- Menace la qualité
- Calcul faux
- Page trop lente
- Données exposées
@@[g] L'examen te demandera de classer. Il y a deux familles. Le risque projet menace le déroulement : le délai, le budget, l'organisation. Exemple : le seul spécialiste de la performance part en congé.
@@[d] Le risque produit menace la qualité, donc les utilisateurs. Exemple : le total de la facture peut être faux dans trois devises.
@@ Une question rapide pour trancher : si cela arrive, qui souffre en premier, le chef de projet ou l'utilisateur du produit ? Un risque projet peut d'ailleurs créer un risque produit. Un retard réduit le temps de test, et un défaut passe.

=== schema | Analyser puis maîtriser
```mermaid
flowchart LR
  I["Identifier"] --> E["Évaluer"]
  E --> A["Répondre"]
  A --> S["Surveiller"]
  S -->|"nouveaux risques"| I
```
@@[I] La gestion des risques est une boucle en quatre temps. On identifie. L'équipe et le métier dressent ensemble une liste large, dans un atelier ou des entretiens. Plus les profils sont variés, meilleure est la liste.
@@[E,A,S] On évalue : probabilité, impact, niveau, puis on classe. On répond, par exemple en testant plus profondément. Et on surveille. Un risque baisse après des tests réussis, un autre apparaît avec un changement de fournisseur. Choisir et ordonner les tests de cette façon s'appelle le test basé sur les risques.

=== tableau | Calculer le niveau de risque
| Risque | Probabilité | Impact | Niveau |
|---|---|---|---|
| R1 double débit | 0,2 | 500 | 100 |
| R4 commande perdue | 0,1 | 800 | 80 |
| R2 page lente | 0,6 | 100 | 60 |
| R3 faute dans l'aide | 0,9 | 2 | 1,8 |
@@ Il existe deux approches. L'approche quantitative multiplie des nombres. L'approche qualitative utilise des mots comme faible, moyen, élevé, et une matrice. Prenons des nombres inventés, avec un impact en milliers de dirhams.
@@[1,2] Le double débit : zéro virgule deux fois cinq cents, soit cent. La commande perdue : zéro virgule un fois huit cents, soit quatre-vingts. C'est l'impact le plus grand, et pourtant il n'est que deuxième.
@@[3,4] La page lente : zéro virgule six fois cent, soit soixante. La faute d'orthographe est presque certaine, mais son niveau est inférieur à deux. Ni la probabilité seule, ni l'impact seul ne suffisent. C'est la combinaison qui compte.

=== tableau | Une matrice pour décider de l'effort
| Probabilité | Impact | Effort de test |
|---|---|---|
| forte | fort | en premier et en profondeur |
| faible | fort | techniques formelles, testeur expérimenté |
| forte | faible | tests rapides, liste de contrôle |
| faible | faible | test léger ou risque accepté |
@@ On n'a pas toujours des nombres fiables. L'approche qualitative utilise alors une matrice, avec des mots. Voici un exemple, à adapter dans ton équipe.
@@[1,2] Probable et grave : on le teste d'abord, avec plusieurs techniques. Rare mais grave : on ne le néglige pas. On choisit des techniques précises et quelqu'un d'expérimenté.
@@[3,4] Fréquent mais peu grave : une liste de contrôle rapide suffit. Rare et peu grave : un test léger, ou une acceptation claire. Écris cette décision, pour que personne ne la découvre plus tard.

=== points | Quatre réponses à un risque
- Atténuer : tester, relire, ajouter un contrôle
- Accepter : on connaît le risque et on vit avec
- Transférer : une assurance, un prestataire
- Prévoir un plan de secours
@@ Une fois le risque connu, on choisit une réponse. Il y en a quatre à reconnaître. Atténuer, c'est réduire la probabilité ou l'impact. Le test sert à cela : meilleures techniques, testeurs expérimentés, revues, bonne indépendance, régression.
@@ Accepter, c'est décider en connaissance de cause. On livre avec un défaut d'affichage mineur, et le client a signé son accord.
@@ Transférer, c'est faire porter la conséquence par quelqu'un d'autre, par exemple avec une assurance.
@@ Le plan de secours, ou plan de contingence, prépare l'après. On garde l'ancien système prêt pendant un mois, au cas où.

=== quiz | Projet ou produit ?
Lequel est un risque produit ?
A. Le périmètre augmente chaque semaine
B. Un inconnu peut lire les commandes d'un client
C. Le fournisseur livre son service en retard
D. Deux membres de l'équipe sont en conflit
Réponse : B
@@ Question. Lequel est un risque produit ? A, le périmètre augmente chaque semaine. B, un inconnu peut lire les commandes d'un client. C, le fournisseur livre en retard. D, deux membres de l'équipe sont en conflit.
@@ Demande-toi qui souffre en premier dans chaque cas.
@@ Réponse B. Une donnée exposée touche directement la qualité du produit, ici la sécurité, et ses utilisateurs. Les trois autres menacent le déroulement du travail : le périmètre, le délai et l'organisation. Ce sont des risques projet.

=== points | Piloter, contrôler, clore
- Piloter : mesurer et comparer au plan
- Contrôler : décider et agir
- Clore : rassembler, archiver, apprendre
@@ Le test est lancé. Il faut maintenant savoir où l'on en est. Piloter, c'est recueillir des informations. Combien de tests exécutés, combien de défauts ouverts, quelle couverture, quels critères de sortie atteints.
@@ Contrôler, c'est réagir. On change les priorités parce qu'un risque s'est réalisé, on décale le calendrier, on demande une personne de plus.
@@ Clore se fait à un jalon : une version livrée, une itération finie, ou même un projet annulé. On archive le testware utile, on rend l'environnement, et on note les leçons.

=== tableau | Deux rapports différents
| Question | Avancement | Clôture |
|---|---|---|
| Quand | régulièrement | à la fin d'un jalon |
| Pour quoi | corriger la route | faire le bilan |
| Contenu | retards, obstacles, suite prévue | évaluation, écarts, leçons |
@@[1] Deux rapports existent, et l'examen aime les confondre. Le rapport d'avancement sort souvent, chaque jour ou chaque semaine. Le rapport de clôture sort une fois, quand le niveau ou le projet est fini.
@@[2,3] Le premier aide à corriger la route. Le second dresse un bilan. Dans le premier, on trouve les obstacles du moment et les tests prévus pour la période suivante. Dans le second, l'évaluation de la qualité, les écarts avec le plan, les risques restants et les leçons apprises.
@@ Adapte aussi la forme au public. Un tableau de bord pour l'équipe, trois phrases claires pour un directeur.

=== points | Que peut-on mesurer ?
- L'avancement : cas exécutés, réussis, en échec
- La qualité du produit : disponibilité, temps de réponse
- Les défauts : nombre, priorité, densité
- La couverture et le risque qui reste
@@ Quelles mesures mettre dans ces rapports ? Choisis-en peu, mais liées à une décision. L'avancement dit si l'on tiendra la date.
@@ La qualité du produit dit s'il se comporte bien, par exemple son temps de réponse ou le temps moyen avant une panne.
@@ Les défauts montrent où le produit est fragile. Regarde leur gravité, pas seulement leur nombre.
@@ Enfin, la couverture et le risque restant disent ce que l'on ne sait pas encore. C'est souvent la question la plus utile pour celui qui doit décider.

=== points | Deux métriques de défauts à savoir calculer
- 45 défauts trouvés avant livraison, 5 après
- Taux de détection : 45 / 50 = 90 %
- 20 000 lignes de code
- Densité : 50 / 20 = 2,5 par millier de lignes
@@ Faisons deux calculs simples, avec des chiffres d'exemple. L'équipe trouve quarante-cinq défauts avant la livraison. Les utilisateurs en trouvent ensuite cinq.
@@ Le taux de détection est la part trouvée à temps. Quarante-cinq divisé par le total, cinquante, donne quatre-vingt-dix pour cent. L'erreur classique est de diviser par quarante-cinq.
@@ La densité rapporte les défauts à la taille. Le produit compte vingt mille lignes, donc vingt milliers.
@@ Cinquante divisé par vingt donne deux virgule cinq défauts par millier de lignes. Sers-t'en pour comparer un produit à lui-même dans le temps, jamais pour noter une personne.

=== schema | Une courbe plate, bonne nouvelle ?
```mermaid
flowchart TD
  A["On ne trouve presque plus de défauts"] --> B{"Teste-t-on autant ?"}
  B -->|"oui"| C["Le produit se stabilise"]
  B -->|"non"| D["On a juste arrêté de chercher"]
  C --> E["Vérifier les critères de sortie"]
  D --> F["Reprendre les tests"]
```
@@[A,B] Le nombre de défauts trouvés chaque semaine baisse. Est-ce que l'on peut livrer ? Pas si vite. Une courbe seule ne dit rien. Il faut la comparer à l'effort de test.
@@[C,E] Si l'on teste autant, avec des tests renouvelés, le produit se stabilise probablement. On regarde alors les critères de sortie.
@@[D,F] Mais si deux testeurs étaient absents, ou si l'environnement est tombé, on a simplement moins cherché. Un bon rapport donne toujours les deux informations ensemble : ce qu'on a trouvé, et combien on a cherché.

=== exercice | Un rapport pour un directeur
- Semaine 3 sur 4 : 200 cas prévus, 120 exécutés
- 102 réussis, 18 en échec
- Le plan prévoyait 150 cas à cette date
- Environnement arrêté 2 jours, 3 défauts bloquants
- Calcule les indicateurs et rédige 5 phrases
@@ Exercice de responsable. Nous sommes à la fin de la troisième semaine sur quatre. Deux cents cas sont prévus, cent vingt sont exécutés, cent deux ont réussi et dix-huit ont échoué.
@@ Le plan prévoyait cent cinquante cas à cette date. L'environnement a été arrêté deux jours, et le paiement a trois défauts bloquants.
@@ Mets la vidéo en pause. Calcule les pourcentages utiles, puis écris cinq phrases pour un directeur pressé.

=== points | Correction : un rapport qui aide à décider
- Exécution : 120 / 200 = 60 %, contre 75 % prévus
- Réussite : 102 / 120 = 85 % des cas exécutés
- Cause : environnement arrêté 2 jours
- Risque : le paiement n'est pas livrable
- Demande : une décision datée
@@ Voici une réponse possible. Ce qui compte, c'est de finir par une décision, pas par un chiffre. Soixante pour cent des cas sont exécutés, contre soixante-quinze prévus. Il manque trente cas.
@@ Parmi les cas exécutés, quatre-vingt-cinq pour cent réussissent. Ne divise pas par deux cents : les cas non joués ne sont ni réussis ni échoués.
@@ La cause principale du retard est connue : l'environnement est resté arrêté pendant deux jours.
@@ En revanche, trois défauts bloquent le paiement. Aujourd'hui, le critère de sortie n'est pas atteint.
@@ On termine par une demande : jeudi, soit les corrections sont confirmées et on livre, soit on décale d'une semaine. Le directeur sait maintenant quoi faire.

=== schema | Le circuit d'un défaut
```mermaid
stateDiagram-v2
  [*] --> Ouvert
  Ouvert --> Corrigé: corriger
  Ouvert --> Rejeté: pas un défaut
  Ouvert --> Différé: plus tard
  Corrigé --> Fermé: confirmé
  Corrigé --> Ouvert: échec
```
@@ Un défaut signalé suit un circuit. Chaque entreprise a le sien, en voici un exemple. Il est ouvert. Quelqu'un l'examine. Ce n'est peut-être pas un défaut : cela peut être un faux positif, une donnée de test fausse, ou une demande d'évolution. On le rejette alors, avec une explication.
@@ Il peut aussi être différé, si on choisit de le traiter plus tard. Sinon, il est corrigé. Le testeur fait un test de confirmation. Si cela passe, on ferme. Si cela échoue, on rouvre. Tu reconnais un diagramme d'états, donc tu sais déjà comment le tester.

=== tableau | Un rapport de défaut complet
| Champ | Exemple |
|---|---|
| Titre | Remise absente à 1000,00 dirhams exactement |
| Contexte | version 4.2.1, recette, Firefox |
| Étapes | se connecter, ajouter l'article, ouvrir le panier |
| Attendu | 900,00, exigence EX-12 |
| Obtenu | 1000,00 |
| Gravité et urgence | sévérité moyenne, priorité haute |
@@ Voici un exemple inventé de rapport complet. Son but est simple : la personne qui le lit doit pouvoir reproduire le problème sans t'appeler.
@@[1,2,3] Le titre dit le problème et la condition. Bug panier ne suffit pas. Le contexte donne la version et l'environnement. Les étapes sont courtes et numérotées.
@@[4,5,6] Le résultat attendu cite sa source, ici l'exigence. Sans lui, le développeur peut répondre que tout est normal. C'est le champ le plus souvent oublié. Enfin, la sévérité et la priorité. Ce n'est pas la même chose, et nous finissons là-dessus.

=== points | Sévérité, priorité et résumé
- Sévérité : l'effet. Priorité : l'urgence
- Risque : probabilité et impact ensemble
- Une métrique se lit avec l'effort de test
- Un rapport utile mène à une décision
@@ La sévérité mesure l'effet du défaut. La priorité mesure l'urgence de le corriger. Un logo faux la veille d'un lancement : sévérité faible, priorité haute. Un plantage dans un écran ouvert une fois par an : sévérité haute, priorité parfois basse.
@@ Retiens aussi qu'un risque se juge avec ses deux facteurs, et qu'il guide l'effort de test.
@@ Une courbe ou un pourcentage n'a de sens qu'avec son contexte. Demande toujours combien de tests ont été joués pendant la période.
@@ Et chaque rapport doit aider quelqu'un à agir. Dans le prochain module, nous parlerons de ce qui rend tout cela possible au quotidien : la gestion de configuration, les outils, et la vraie rentabilité de l'automatisation.
