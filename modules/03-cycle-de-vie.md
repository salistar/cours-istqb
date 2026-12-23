# 3. Tester dans le cycle de vie du logiciel
> Placer les tests dans un cycle en V, agile ou DevOps, et distinguer niveaux de test, types de test, confirmation, régression et maintenance.

=== titre | Tester dans le cycle de vie
Cycle en V, agile, DevOps, niveaux, types et maintenance
@@ Ici Idriss Kriouile, Tech Lead Automation et QA. Tu connais maintenant les activités de test. Mais quand les fait-on ? La réponse dépend de la façon dont l'équipe construit le logiciel. C'est le chapitre deux du programme, et il apporte six questions à l'examen.

=== definition | Le cycle de vie du logiciel
Cycle de vie du développement logiciel (SDLC)
Représentation des phases et des activités de développement, avec leur ordre et leurs liens.
Exemples : cycle en V, développement itératif, développement incrémental.
@@ On parle de cycle de vie du développement logiciel, avec le sigle anglais SDLC. C'est la carte des activités, de la première idée jusqu'à la livraison.
@@ Dans un modèle séquentiel, chaque phase commence quand la précédente est finie. La cascade et le cycle en V en font partie.
@@ Dans un modèle itératif, on construit une version simple, puis on la refait en mieux. Dans un modèle incrémental, on ajoute un morceau utilisable après l'autre. Les équipes agiles combinent souvent les deux.

=== schema | Le cycle en V
```mermaid
flowchart LR
  B["Besoins"] -.-> A["Acceptation"]
  X["Exigences"] -.-> S["Test système"]
  R["Architecture"] -.-> I["Intégration"]
  D["Conception détaillée"] -.-> C["Composants"]
```
@@[B,A] Le cycle en V associe chaque phase de développement, à gauche, à un niveau de test, à droite. Les besoins des utilisateurs servent de base aux tests d'acceptation.
@@[X,S,D,C] Les exigences du système servent de base au test système. L'architecture sert de base au test d'intégration. Et la conception détaillée sert de base aux tests de composants.
@@ Le point important est le moment. On n'attend pas que le code soit prêt pour écrire les tests. Dès que les exigences existent, on les relit et on conçoit les tests système. L'exécution, elle, vient plus tard.

=== tableau | Séquentiel ou agile : ce qui change
| Sujet | Séquentiel | Agile |
|---|---|---|
| Tests dynamiques | tard | à chaque itération |
| Documentation | détaillée | légère |
| Régression | en fin de projet | très fréquente |
| Automatisation | utile | presque obligatoire |
@@[1] Comparons deux équipes. La première livre après dix-huit mois. La seconde livre toutes les deux semaines. La première exécute ses tests tard, car le code arrive tard. La seconde teste une petite partie du produit à chaque itération.
@@[2] La première écrit des documents détaillés, souvent exigés par contrat. La seconde préfère des documents courts et des échanges directs.
@@[3,4] La seconde change le code sans arrêt. Elle doit donc rejouer la régression très souvent, et seule l'automatisation rend cela possible. C'est pour cette raison qu'agilité et automatisation vont ensemble.

=== comparaison | Étude de cas : le premier mois
## Projet de 18 mois
- Relire les exigences
- Écrire le plan de test
- Concevoir les tests système
## Livraison toutes les 2 semaines
- Préciser les critères
- Tester deux itérations
- Lancer l'intégration continue
@@ Un cas d'école pour rendre cela concret. Deux équipes démarrent le même jour. Que font leurs testeurs pendant le premier mois ?
@@[g] Dans le projet long, il n'y a rien à exécuter. Pourtant les testeurs ne sont pas inactifs : ils relisent les exigences, écrivent le plan de test et conçoivent les tests système.
@@[d] Dans l'équipe agile, ils ont déjà terminé deux itérations. Ils ont précisé les critères d'acceptation avec le métier, testé de petites fonctions, et mis en route les premiers tests automatisés. Dans les deux cas, le travail de test commence dès le premier jour. C'est seulement sa forme qui change.

=== points | Quatre bonnes pratiques valables partout
- À chaque activité de développement, une activité de test
- À chaque niveau de test, ses propres objectifs
- La conception des tests commence tôt
- Les testeurs relisent les documents dès le brouillon
@@ Quel que soit le modèle, quatre pratiques restent vraies. Une question d'examen peut te demander laquelle s'applique à tous les cycles. Un. Pour chaque activité de développement, il existe une activité de test correspondante. Ainsi, tout est contrôlé.
@@ Deux. Chaque niveau de test a un but différent. Sinon, on teste trois fois la même chose et on oublie le reste.
@@ Trois. L'analyse et la conception des tests d'un niveau commencent pendant la phase de développement correspondante.
@@ Quatre. Les testeurs participent aux revues dès qu'une première version existe, pas après la signature.

=== tableau | TDD, ATDD et BDD
| Approche | On part de | On écrit d'abord |
|---|---|---|
| TDD | un petit morceau de code | un test de composant |
| ATDD | des critères d'acceptation | un test d'acceptation |
| BDD | un comportement souhaité | un scénario lisible |
@@[1] Trois approches écrivent le test avant le code. Leurs sigles se ressemblent, alors regarde bien le point de départ. Le TDD est le développement guidé par les tests. Le développeur écrit un petit test qui échoue, puis le code qui le fait passer, puis il nettoie.
@@[2] L'ATDD part des critères d'acceptation. L'équipe écrit ensemble les tests qui diront que la fonction convient. Nous le pratiquerons dans le module huit.
@@[3] Le BDD décrit un comportement en langage simple, souvent sous la forme étant donné, quand, alors. Ces phrases deviennent ensuite des tests exécutables.

=== schema | DevOps et l'intégration continue
```mermaid
flowchart LR
  A["Code envoyé"] --> B["Construction"]
  B --> C["Analyse statique"]
  C --> D["Tests de composants"]
  D --> E["Tests d'intégration"]
  E --> F["Déploiement de test"]
  F -->|"retour rapide"| A
```
@@ DevOps rapproche le développement, le test et l'exploitation. Au centre, il y a l'intégration continue et la livraison continue, que l'on note CI et CD.
@@[A,B,C,D] À chaque envoi de code, une machine construit l'application toute seule. Elle lance ensuite l'analyse statique, puis les tests de composants. En quelques minutes, le développeur sait s'il a cassé quelque chose.
@@[E,F] Puis viennent les tests plus larges, sur un environnement recréé à l'identique. Le gain est un retour rapide et moins de répétition manuelle. Le prix est une chaîne à construire et à entretenir. Et le test manuel reste nécessaire, surtout du point de vue de l'utilisateur.

=== definition | Shift left : tester plus tôt
Shift left
Faire des activités de test plus tôt dans le cycle de vie, sans supprimer les tests tardifs.
Exemple : faire relire une exigence par un testeur avant d'écrire le code.
@@ Shift left veut dire décaler vers la gauche. Sur un calendrier, la gauche, c'est le début du projet. Relire une spécification avec un œil de testeur, écrire les tests avant le code, lancer l'analyse statique dès l'envoi du code, mesurer la performance d'un seul composant : tout cela est du shift left.
@@ Attention au piège. Tester plus tôt ne veut pas dire arrêter de tester à la fin. Et cela demande un effort supplémentaire au début, en échange d'une économie attendue ensuite.

=== tableau | Les cinq niveaux de test
| Niveau | Objet testé | Défaut typique |
|---|---|---|
| Composants | une fonction isolée | calcul faux |
| Intégration de composants | leurs échanges | paramètre mal transmis |
| Système | le produit entier | parcours incomplet |
| Intégration de systèmes | liens avec l'extérieur | format refusé |
| Acceptation | l'aptitude à l'usage | processus inadapté |
@@[1] Voici les cinq niveaux de test. Un niveau, c'est un groupe d'activités organisé autour d'un objet testé. Le test de composants vérifie une pièce isolée. Il est souvent écrit par le développeur.
@@[2,3] L'intégration de composants vérifie les échanges entre les pièces d'un même système. Le test système regarde le produit complet, avec ses parcours et ses qualités comme la rapidité.
@@[4,5] L'intégration de systèmes vérifie les liens avec l'extérieur : une banque, un transporteur, un service d'une autre équipe. L'acceptation répond à la question : peut-on l'utiliser et le déployer ? Elle prend plusieurs formes : par les utilisateurs, par les exploitants, par contrat, par règlement, ou encore alpha et bêta.

=== comparaison | Fonctionnel et non fonctionnel
## Fonctionnel
- Ce que le système fait
- Le total est-il juste ?
- L'e-mail part-il ?
## Non fonctionnel
- Comment il se comporte
- Répond-il assez vite ?
- Est-il sûr et accessible ?
@@[g] Le type de test est une autre question que le niveau. Il décrit ce que l'on veut évaluer. Le test fonctionnel vérifie ce que le système doit faire. Calculer un total, enregistrer une commande, envoyer un message.
@@[d] Le test non fonctionnel vérifie comment il se comporte. Performance, sécurité, compatibilité, facilité d'usage, fiabilité.
@@ Il existe aussi la boîte noire, où les tests viennent de la spécification, et la boîte blanche, où ils viennent de la structure interne. Ces quatre types s'appliquent à tous les niveaux. Mesurer la vitesse d'une seule fonction, c'est un test non fonctionnel de composant.

=== tableau | Croiser niveau et type
| Situation | Niveau | Type |
|---|---|---|
| Chronométrer une fonction de tri | composants | non fonctionnel |
| Couvrir les branches d'une méthode | composants | boîte blanche |
| Un comptable essaie la clôture du mois | acceptation | fonctionnel |
| Restaurer une sauvegarde avant ouverture | acceptation | non fonctionnel |
@@ Entraînons-nous à croiser les deux axes. Pour chaque situation, demande-toi d'abord quel objet on teste, puis quelle qualité on évalue.
@@[1,2] On chronomètre une fonction de tri toute seule. L'objet est une pièce isolée, la qualité est la vitesse. On couvre les branches d'une méthode. C'est encore un composant, mais les tests viennent du code : boîte blanche.
@@[3] Un comptable vérifie que la clôture du mois convient à son travail. C'est un futur utilisateur, donc l'acceptation, et il regarde ce que fait le système.
@@[4] Un administrateur restaure une sauvegarde avant l'ouverture. C'est l'acceptation opérationnelle, et il évalue la capacité à se relever d'une panne.

=== quiz | Quel niveau ?
On vérifie que ton site échange correctement avec le service de la banque. Quel niveau ?
A. Composants
B. Intégration de composants
C. Intégration de systèmes
D. Acceptation
Réponse : C
@@ Question. On vérifie que ton site échange correctement avec le service de paiement de la banque. Est-ce un test de composants, d'intégration de composants, d'intégration de systèmes ou d'acceptation ?
@@ Réfléchis : la banque fait-elle partie de ton système ?
@@ Réponse C, l'intégration de systèmes, car la banque est un système externe. Si ton panier échangeait avec ton propre service de facturation, dans le même produit, ce serait l'intégration de composants. Et personne ici ne juge l'aptitude à l'usage, donc ce n'est pas de l'acceptation.

=== schema | Après une correction
```mermaid
flowchart LR
  D["Défaut corrigé"] --> C{"Confirmation"}
  C -->|"échec"| R["Rouvrir le défaut"]
  C -->|"succès"| G{"Régression"}
  G -->|"échec"| N["Nouveau défaut"]
  G -->|"succès"| F["Fermer"]
```
@@[D,C] Un développeur t'annonce qu'un défaut est corrigé. Deux tests différents t'attendent. D'abord la confirmation. Tu rejoues ce qui avait échoué. Si l'échec revient, tu rouvres le défaut.
@@[G] Ensuite la régression. Tu vérifies que la correction n'a rien abîmé ailleurs, dans le même composant, dans un autre, ou dans un système connecté.
@@[N,F] Si quelque chose d'autre casse, c'est un nouveau défaut. Sinon, tu peux fermer. Jusqu'où aller en régression ? C'est l'analyse d'impact qui le dit. Et comme ces suites se répètent et grandissent, ce sont les premières que l'on automatise.

=== points | La maintenance déclenche des tests
- Une modification : évolution, correction, correctif urgent
- Une migration ou une mise à niveau de l'environnement
- Un retrait : archiver, puis savoir restaurer
@@ Le logiciel est livré, mais le test continue. Trois événements déclenchent un test de maintenance. Le premier est une modification. Plus elle est risquée et large, plus on teste. Un correctif urgent n'échappe pas à la règle, même s'il est petit.
@@ Le deuxième est une migration : nouvelle base de données, nouveau serveur, nouvelle version du système. On teste le nouvel environnement et les données transférées.
@@ Le troisième est le retrait d'une application. Imagine une paie que l'on arrête, avec des bulletins à garder plusieurs années. On teste l'archivage, et surtout la restauration, car une archive illisible ne sert à rien.

=== points | La rétrospective
- Qu'est-ce qui a bien marché ?
- Qu'est-ce qui n'a pas marché ?
- Que change-t-on, et qui s'en occupe ?
@@ À la fin d'une itération ou d'un projet, l'équipe se réunit pour progresser. C'est la rétrospective. On commence par ce qui a réussi, pour le garder. Par exemple, les données de test créées automatiquement.
@@ On parle ensuite de ce qui a bloqué, sans chercher un coupable. Par exemple, un environnement en panne deux jours.
@@ Enfin, on décide d'une action, avec un nom et une date. Sans suivi, la même plainte revient à chaque réunion.

=== exercice | Confirmation ou régression ?
- Défaut corrigé : « pas de remise à 1000 dirhams »
- 1. Rejouer la commande à 1000 dirhams
- 2. Passer une commande à 200 dirhams
- 3. Imprimer une ancienne facture
@@ À toi. Le défaut était : la remise ne s'applique pas à mille dirhams. Il vient d'être corrigé.
@@ Classe trois tests. Un : rejouer la commande à mille dirhams. Deux : passer une commande à deux cents dirhams. Trois : imprimer une ancienne facture.
@@ Mets la vidéo en pause et écris confirmation ou régression pour chacun.

=== points | Correction et résumé
- Test 1 : confirmation. Tests 2 et 3 : régression
- Niveau : l'objet testé. Type : ce qu'on évalue
- Tester tôt, sans oublier la fin
@@ Le premier test rejoue l'échec, c'est la confirmation. Les deux autres surveillent des comportements qui marchaient déjà, c'est la régression.
@@ Garde aussi ces deux axes séparés. Le niveau dit quel objet on teste. Le type dit quelle qualité on évalue.
@@ Et retiens l'idée centrale du chapitre : le test commence dès les premiers documents. Justement, comment trouver des défauts dans un document ? C'est le sujet du prochain module, le test statique et les revues.
