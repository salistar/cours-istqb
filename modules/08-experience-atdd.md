# 8. Expérience, exploration et ATDD
> Utiliser l'estimation d'erreurs, le test exploratoire et les listes de contrôle, puis écrire des tests d'acceptation à partir d'une story.

=== titre | Expérience et ATDD
Estimer les erreurs, explorer, vérifier et construire à plusieurs
@@ Ici Idriss Kriouile, Tech Lead Automation et QA. Les techniques des trois derniers modules partent d'un texte ou d'un code. Mais que fais-tu quand la spécification tient en trois lignes ? Tu utilises ton expérience, et tu parles aux autres. C'est la fin du chapitre quatre, avec une question de niveau trois sur l'ATDD.

=== schema | Trois techniques, trois points de départ
```mermaid
flowchart LR
  A["Ce que je sais"] -->|"défauts connus"| B["Estimation d'erreurs"]
  A -->|"question ouverte"| C["Test exploratoire"]
  A -->|"points habituels"| D["Liste de contrôle"]
```
@@[B] Le programme cite trois techniques fondées sur l'expérience. La différence est dans le point de départ. Tu connais des défauts probables ? Tu fais de l'estimation d'erreurs.
@@[C,D] Tu as une question ouverte et tu veux apprendre en testant ? Tu fais du test exploratoire. Tu as des points à vérifier à chaque fois ? Tu utilises une liste de contrôle.
@@ Elles dépendent beaucoup de la personne qui teste. C'est leur force, car elles trouvent ce que les autres techniques oublient. C'est aussi leur limite.

=== points | L'estimation d'erreurs
- Les défauts déjà vus dans cette application
- Les erreurs habituelles des développeurs
- Les pannes connues d'applications semblables
- Attaque par fautes : une liste, puis un test par défaut
@@ L'estimation d'erreurs consiste à deviner, intelligemment, où ça va casser. On s'appuie sur trois sources. L'histoire de l'application. Si l'export a déjà cassé trois fois, il mérite une nouvelle visite.
@@ Les erreurs classiques des développeurs : une limite décalée, une valeur vide non prévue, une addition qui déborde.
@@ Et les applications du même genre. Tous les sites de vente ont connu le double clic sur le bouton payer.
@@ Quand on fait cela avec méthode, on parle d'attaque par fautes. On écrit d'abord une liste de défauts possibles, puis un test pour provoquer chacun d'eux.

=== points | Une liste d'attaques pour un import de fichier
- Fichier vide, ou en-tête seul
- Colonne absente ou dans le désordre
- Accents, apostrophes et point-virgule dans un nom
- Même client deux fois
- 100 000 lignes
- Fichier d'un autre format renommé
@@ Exemple travaillé. Tu dois tester l'import d'une liste de clients par fichier. Voici six attaques, et pour chacune le défaut que l'on cherche. Un fichier vide : le programme annonce-t-il un succès avec zéro ligne, ou un problème ?
@@ Une colonne absente : met-il le téléphone dans la case de la ville ?
@@ Un nom avec un accent ou un point-virgule : le texte est-il abîmé ou coupé en deux ?
@@ Un doublon : crée-t-il deux clients, ou remplace-t-il le premier sans prévenir ?
@@ Cent mille lignes : l'écran reste-t-il bloqué sans explication, ou montre-t-il une progression et un moyen d'annuler ?
@@ Et une image renommée en fichier texte : le message d'erreur est-il compréhensible pour un humain ?

=== definition | Le test exploratoire
Test exploratoire
Concevoir, exécuter et évaluer des tests en même temps, en apprenant à connaître l'objet testé.
Exemple : une session de 60 minutes sur le paiement refusé.
@@ Le test exploratoire n'est pas du clic au hasard. Tu observes, tu te poses une question, tu fais un essai, et le résultat te donne l'essai suivant.
@@ Il est très utile quand la spécification est pauvre ou quand le temps manque. Il complète les techniques formelles, et rien n'interdit de les utiliser en route. Un explorateur qui voit un champ numérique pense tout de suite aux limites.
@@ En revanche, il n'est pas adapté quand un auditeur exige une preuve de couverture complète, ou quand il faut rejouer exactement la même chose chaque nuit.

=== points | Une session avec une charte
- Explorer : le paiement avec des cartes refusées
- Avec : trois cartes de test et deux onglets ouverts
- Pour découvrir : des pertes de panier
- Durée fixe, notes, puis compte rendu
@@ Comment garder une trace et un cap ? On travaille par sessions, avec une charte. La charte est l'objectif de la session. Elle dit d'abord ce que l'on explore. Ici, le paiement quand la carte est refusée.
@@ Elle précise ensuite les moyens : des cartes de test, un navigateur, deux onglets.
@@ Elle indique enfin l'information recherchée. Nous cherchons des situations où le panier disparaît.
@@ La durée est fixée, par exemple soixante minutes. On note les essais et les surprises. À la fin, on raconte ce que l'on a vu à une autre personne, et on décide de la session suivante.

=== points | Une bonne liste de contrôle
- Des questions vérifiables une par une
- Rien de vague comme « le site est-il bon ? »
- Rien qu'un outil vérifie mieux
- Courte, et mise à jour après chaque surprise
@@ Troisième technique, la liste de contrôle. Elle a l'air simple, et elle est souvent mal faite. Chaque ligne est une question à laquelle on répond par oui ou par non. Par exemple : le message d'erreur dit-il comment corriger ?
@@ Une question comme : le site est-il bon, ne sert à rien. Deux testeurs donneraient deux réponses.
@@ Le respect des règles de nommage dans le code n'a rien à y faire non plus. Un outil d'analyse statique le vérifie mieux que nous.
@@ Et la liste vit. On retire les points qui ne trouvent plus rien, et on ajoute les défauts récents. Sinon, comme tous les tests, elle s'use.

=== quiz | Quelle technique ?
Une testeuse note les défauts déjà vus sur des formulaires, puis crée un test pour provoquer chacun.
A. Valeurs limites
B. Attaque par fautes
C. Test exploratoire
D. Transitions d'état
Réponse : B
@@ Question. Une testeuse note les défauts déjà vus sur des formulaires, puis elle crée un test pour provoquer chacun. Fait-elle des valeurs limites, une attaque par fautes, du test exploratoire ou des transitions d'état ?
@@ Repère les deux étapes dans l'énoncé : une liste d'abord, des tests ensuite.
@@ Réponse B, une attaque par fautes, la forme méthodique de l'estimation d'erreurs. En exploratoire, les tests naissent pendant l'exécution, pas avant. Les deux autres techniques partent d'une règle ou d'un modèle d'états, pas de défauts passés.

=== points | Une story : carte, conversation, confirmation
- Carte : le support qui porte la story
- Conversation : comment on va l'utiliser
- Confirmation : les critères d'acceptation
@@ Passons aux approches collaboratives. Leur but n'est plus seulement de trouver des défauts, mais de les éviter, en parlant avant de coder.
@@ Une story décrit un besoin du point de vue d'un utilisateur. On la résume par trois C. Le premier est la carte, un papier ou une ligne dans un outil. Elle est courte, exprès.
@@ Le deuxième est la conversation. Le métier, le développement et le test discutent de l'usage réel. C'est la partie la plus précieuse.
@@ Le troisième est la confirmation : les critères qui diront que la story est terminée et acceptée. C'est là que le testeur apporte le plus.

=== tableau | INVEST : une story de qualité
| Lettre | Sens | Mauvais signe |
|---|---|---|
| I | indépendante | bloquée par trois autres |
| N | négociable | solution imposée |
| V | valorisable | personne n'en profite |
| E | estimable | trop floue |
| S | petite (small) | dure deux mois |
| T | testable | « facile à utiliser » |
@@[1,2] Pour juger une story, on utilise un moyen mémo : INVEST. Six lettres, six qualités. Indépendante : on peut la livrer sans attendre toutes les autres. Négociable : elle laisse de la place à la discussion.
@@[3,4,5] Valorisable : quelqu'un y gagne quelque chose. Estimable : l'équipe comprend assez pour donner une taille. Small, petite : elle tient dans une itération.
@@[6] Testable, et c'est ton affaire. Si personne ne sait comment vérifier la story, c'est peut-être qu'elle est trop floue, qu'elle n'a pas de vraie valeur, ou que le métier a besoin d'aide pour tester.

=== comparaison | Deux formes de critères d'acceptation
## Orientée scénario
- Étant donné un contexte
- Quand une action se produit
- Alors un résultat attendu
## Orientée règle
- Une liste de points à vérifier
- Un tableau d'entrées
- Et de sorties attendues
@@ Les critères d'acceptation fixent le périmètre et l'accord entre les personnes. Ils décrivent les cas qui marchent et les cas qui doivent être refusés. Deux formes sont courantes.
@@[g] La forme scénario raconte un exemple. Étant donné un panier vide, quand j'ajoute un livre, alors le compteur affiche un. En anglais, on dit Given, When, Then.
@@[d] La forme règle donne une liste ou un tableau. Par exemple, chaque tranche de montant avec les frais de port attendus.
@@ L'équipe choisit la forme la plus claire. Un tableau est souvent meilleur pour un calcul, un scénario est meilleur pour un parcours.

=== schema | Le déroulé de l'ATDD
```mermaid
flowchart LR
  A["Atelier à plusieurs"] --> B["Tests positifs"]
  B --> C["Tests négatifs"]
  C --> D["Tests non fonctionnels"]
  D --> E["Développer"]
```
@@ L'ATDD, le développement guidé par les tests d'acceptation, met tout cela dans l'ordre. Les tests sont écrits avant le code.
@@[A,B] On commence par un atelier de spécification. On analyse la story, on lève les ambiguïtés, on complète les critères. On écrit ensuite les cas positifs : le chemin normal, sans erreur.
@@[C,D,E] Puis les cas négatifs : ce qui doit être refusé. Puis les aspects non fonctionnels, comme le temps de réponse ou la facilité d'usage. Alors seulement, on développe. Une fois automatisés, ces tests deviennent des exigences que l'on peut exécuter.

=== tableau | Exemple : réserver un court de tennis
| Test | Situation | Résultat attendu |
|---|---|---|
| 1. Positif | 0 réservation, dans 7 jours | confirmée |
| 2. Positif | 1 réservation, demain | confirmée |
| 3. Négatif | 0 réservation, dans 8 jours | refus, limite 7 jours |
| 4. Négatif | 2 réservations, demain | refus, limite de 2 |
| 5. Non fonctionnel | 0 réservation, demain | en moins de 2 s |
@@ Voici un exemple complet. En tant qu'adhérent, je veux réserver un court de tennis, afin d'être sûr de jouer. Trois critères : sept jours à l'avance au plus, deux réservations actives au plus, et une confirmation en moins de deux secondes.
@@[1,2] Deux tests positifs. Le septième jour et la deuxième réservation sont juste à la limite. Nous réutilisons les valeurs limites.
@@[3,4,5] Deux tests négatifs, juste de l'autre côté. Le refus doit expliquer la raison. Et un test pour le temps de réponse.
@@ Et si le court est déjà pris ? La story n'en parle pas. Ce n'est pas un test à inventer tout seul, c'est une question à poser pendant l'atelier.

=== points | Quatre règles pour les tests d’acceptation
- Chaque test vient d'un critère
- Aucun test ne sort de la story
- Deux tests ne vérifient pas la même chose
- Le métier doit pouvoir les lire
@@ Comment savoir si tes tests d'acceptation sont bons ? Une question d'examen peut te donner une liste et demander lequel ne convient pas.
@@ Relie chaque test à un critère. Si tu n'y arrives pas, il manque un critère, ou le test est de trop.
@@ Payer le court par carte serait hors sujet. C'est peut-être utile, mais c'est une autre story.
@@ Réserver demain, puis réserver après-demain, c'est le même comportement. Un seul des deux suffit.
@@ Enfin, écris avec les mots du métier. Si une phrase parle de bouton bleu et d'identifiant technique, la personne qui a demandé la fonction ne pourra pas la valider.

=== exercice | Le bon d'achat
- Story : utiliser un bon d'achat afin de payer moins
- Un seul bon par commande
- Montant minimal : 200 dirhams
- Un bon expiré est refusé avec un message
- Écris les tests dans l'ordre conseillé
@@ À toi. En tant que client, je veux utiliser un bon d'achat, afin de payer moins. Trois critères : un seul bon par commande, un montant minimal de deux cents dirhams, et un bon expiré refusé avec un message.
@@ Écris les tests positifs, puis les négatifs. Cherche aussi un test que tu refuserais d'ajouter.
@@ Mets la vidéo en pause. Pense aux limites.

=== tableau | Correction de l'exercice
| Type | Situation | Attendu |
|---|---|---|
| Positif | bon valide, 200,00 | réduction appliquée |
| Négatif | bon valide, 199,99 | refus, minimum indiqué |
| Négatif | second bon ajouté | refus, un seul bon |
| Négatif | bon expiré hier, 300 | refus, message clair |
@@[1,2] Le test positif se place exactement sur deux cents dirhams. S'il passe, les montants plus grands devraient passer aussi. Le premier négatif est un centime en dessous. À l'atelier, demande si le minimum se calcule avant ou après les autres remises.
@@[3,4] Puis le second bon et le bon expiré. Chaque test ne viole qu'une seule règle, pour éviter le masquage. Lequel refuser ? Par exemple, rembourser un bon non utilisé. La story n'en parle pas du tout.

=== points | À retenir
- L'expérience complète les techniques formelles
- Exploratoire : une charte, une durée, un compte rendu
- Trois C et INVEST pour une bonne story
- ATDD : positifs, négatifs, puis non fonctionnels
@@ Résumons. L'expérience trouve ce que les règles oublient, mais elle dépend de la personne.
@@ L'exploration se prépare avec une charte, se limite dans le temps, et se raconte à la fin.
@@ Une story contient une carte, une conversation et une confirmation, et on la juge avec INVEST.
@@ En ATDD, les tests viennent avant le code, dans un ordre précis. Nous avons fini le chapitre quatre. Dans le prochain module, on change de rôle : on passe à la gestion, avec le plan de test, les estimations et l'ordre d'exécution. Ressors ta feuille de calcul.
