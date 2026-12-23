## 1. Pourquoi tester : l'examen et les fondamentaux

**Auteur : Idriss Kriouile, Tech Lead Automation et QA chez ALTEN, ingénieur QA senior.**

Ce support accompagne les douze vidéos du cours. Il est indépendant et non accrédité par l'ISTQB. Les exemples et les questions sont inventés. Le document de référence reste le syllabus officiel CTFL v4.0, gratuit, à lire au moins une fois en entier.

### L'examen

| Élément | Valeur |
|---|---|
| Questions | 40, à choix multiples, 1 point chacune |
| Réussite | 26 points, soit 65 % |
| Durée | 60 minutes, ou 75 si l'examen n'est pas dans ta langue maternelle |
| Points négatifs | aucun dans les règles publiées : réponds à tout |

```barres Questions par chapitre
4. Conception des tests | 11 | 11 questions
5. Gestion des tests | 9 | 9 questions
1. Fondamentaux | 8 | 8 questions
2. Cycle de vie | 6 | 6 questions
3. Test statique | 4 | 4 questions
6. Outils | 2 | 2 questions
```

Trois niveaux : **K1** se souvenir (8 questions), **K2** comprendre (24), **K3** appliquer (8). Compte environ 1 minute pour K1 et K2, 3 minutes pour K3.

### Définir le test

:::def Test
Ensemble d'activités qui découvrent des défauts et évaluent la qualité de produits de travail. Le test **dynamique** exécute le logiciel. Le test **statique** examine un document ou du code sans l'exécuter.
:::

- **Vérification** : le système respecte-t-il les exigences spécifiées ?
- **Validation** : répond-il au besoin réel, dans son environnement d'utilisation ?
- **Test** : montrer un problème. **Débogage** : reproduire, trouver la cause, corriger. Un test de confirmation vérifie ensuite la correction.

```mermaid De la cause racine à la défaillance
flowchart LR
  R[Cause racine] --> E[Erreur]
  E --> D[Défaut]
  D -->|si exécuté| F[Défaillance]
```

| Terme | Où | Exemple |
|---|---|---|
| Cause racine | la situation | exigences sans exemple chiffré |
| Erreur | la personne | confond « plus de » et « à partir de » |
| Défaut | le produit de travail | `montant > 1000` |
| Défaillance | le comportement observé | pas de remise à 1000 dirhams |

### Les sept principes

| Principe | Conséquence |
|---|---|
| 1. Le test montre la présence de défauts, pas leur absence | Parler de confiance, pas de preuve |
| 2. Le test exhaustif est impossible | Choisir par technique et par risque |
| 3. Tester tôt économise du temps et de l'argent | Relire et concevoir avant le code |
| 4. Les défauts se regroupent | Concentrer l'effort |
| 5. Les tests s'usent | Renouveler tests et données |
| 6. Le test dépend du contexte | Adapter l'approche |
| 7. L'absence de défauts est une illusion | Valider avec les utilisateurs |

:::piege Tests usés et régression
Rejouer une suite de régression garde un intérêt : elle vérifie que rien n'a cassé. C'est la découverte de **nouveaux** défauts qui diminue.
:::

## 2. Le processus de test, ses produits et ses rôles

Le **test** regarde le produit et corrige. L'**assurance qualité** (QA) regarde le processus et prévient. Le test est une forme de contrôle qualité.

| Activité | Question | Produits de travail |
|---|---|---|
| Planification | Pourquoi, avec qui, jusqu'où ? | Plan de test, registre des risques |
| Pilotage et contrôle | Où en est-on, que change-t-on ? | Rapports d'avancement, directives |
| Analyse | Quoi tester ? | Conditions de test |
| Conception | Comment tester ? | Cas de test, chartes |
| Implémentation | Tout est-il prêt ? | Scripts, données, suites, calendrier |
| Exécution | Que se passe-t-il ? | Journaux, rapports de défaut |
| Clôture | Qu'a-t-on appris ? | Rapport de clôture, améliorations |

:::piege Trois activités voisines
Trouver ce qu'il faut couvrir : **analyse**. Choisir les valeurs, le résultat attendu, ou dire quelles données il faudra : **conception**. Fabriquer les données et l'environnement : **implémentation**.
:::

```mermaid La traçabilité
flowchart LR
  B[Exigence] <--> C[Condition]
  C <--> T[Cas de test]
  T <--> R[Résultat]
  R <--> D[Défaut]
  K[Risque] <--> T
```

La traçabilité sert à mesurer la couverture, à connaître le risque restant, à trouver les tests touchés par un changement, à préparer un audit et à écrire des rapports compréhensibles.

**Deux rôles.** La gestion des tests porte surtout la planification, le pilotage, le contrôle et la clôture. Le rôle de testeur porte surtout l'analyse, la conception, l'implémentation et l'exécution. Une même personne peut tenir les deux.

**Équipe entière.** Toute personne compétente peut faire toute tâche, et chacun est responsable de la qualité.

**Indépendance.** Du plus faible au plus fort : l'auteur, un collègue de l'équipe, un testeur hors de l'équipe, un testeur hors de l'organisation. On gagne un autre regard. On risque l'isolement, une relation tendue, un goulot et des développeurs moins impliqués.

:::exo 2.1 | Ranger les tâches | facile
Donne l'activité : (1) archiver les scripts utiles ; (2) lister ce qui est testable dans une story ; (3) demander un testeur de plus à cause d'un retard ; (4) comparer l'obtenu à l'attendu ; (5) créer dix clients de test dans la base.
:::

## 3. Tester dans le cycle de vie

```cycle-v Chaque phase de développement a son niveau de test
Besoins des utilisateurs | Tests d'acceptation
Exigences du système | Tests système
Architecture | Tests d'intégration
Conception détaillée | Tests de composants
Code
```

Quatre pratiques valables dans tous les cycles de vie :
1. à chaque activité de développement correspond une activité de test ;
2. chaque niveau de test a ses propres objectifs ;
3. l'analyse et la conception des tests commencent pendant la phase de développement correspondante ;
4. les testeurs relisent les documents dès le brouillon.

| Approche | On part de | On écrit d'abord |
|---|---|---|
| TDD | un petit morceau de code | un test de composant |
| ATDD | les critères d'acceptation | un test d'acceptation |
| BDD | un comportement souhaité | un scénario Given / When / Then |

**DevOps** apporte un retour rapide, des environnements stables et moins de répétition manuelle. Il demande une chaîne à construire et à entretenir. **Shift left** veut dire tester plus tôt, sans supprimer les tests tardifs.

| Niveau | Objet | Défaut typique |
|---|---|---|
| Composants | une pièce isolée | calcul faux |
| Intégration de composants | les échanges internes | paramètre mal transmis |
| Système | le produit entier | parcours incomplet |
| Intégration de systèmes | les liens avec l'extérieur | format refusé |
| Acceptation | l'aptitude à l'usage et au déploiement | processus inadapté |

Quatre types de test existent à tous les niveaux : **fonctionnel** (ce que fait le système), **non fonctionnel** (comment il se comporte), **boîte noire** (tiré de la spécification), **boîte blanche** (tiré de la structure).

```mermaid Après une correction
flowchart LR
  D[Défaut corrigé] --> C{Confirmation}
  C -->|échec| R[Rouvrir]
  C -->|succès| G{Régression}
  G -->|échec| N[Nouveau défaut]
  G -->|succès| F[Fermer]
```

La **maintenance** déclenche des tests dans trois cas : une modification, une migration, un retrait. Au retrait, teste l'archivage et surtout la restauration.

:::exo 3.1 | Niveau et type | moyen
Donne le niveau et le type : (1) chronométrer une fonction de tri seule ; (2) un comptable vérifie que la clôture mensuelle convient à son travail ; (3) vérifier l'échange entre ton site et la banque.
:::

## 4. Le test statique et les revues

| | Statique | Dynamique |
|---|---|---|
| Ce qu'on trouve | le défaut, directement | une défaillance |
| Objets | tout produit lisible | ce qui s'exécute |
| Exemple propre | code jamais atteint, exigence ambiguë | lenteur sous charge |

```mermaid Les cinq activités d'une revue
flowchart LR
  A[Planifier] --> B[Lancer]
  B --> C[Relire seul]
  C --> D[Analyser]
  D --> E[Corriger]
```

| Type | Mené par | But principal |
|---|---|---|
| Informelle | personne en particulier | détecter des anomalies |
| Walkthrough | l'auteur | expliquer, former, s'accorder |
| Revue technique | un modérateur | accord ou décision technique |
| Inspection | un responsable, jamais l'auteur | trouver le maximum d'anomalies |

**Rôles.** Le manager décide quoi relire et donne les moyens. L'auteur crée et corrige. Le modérateur anime. Le scribe note. Le réviseur examine. Le responsable de la revue organise l'ensemble.

:::retenir Une revue réussie
- Un but clair et des critères de sortie
- De petits morceaux et du temps de préparation
- On juge le document, jamais la personne
:::

:::exo 4.1 | Une exigence à réparer | moyen
« Le système doit répondre rapidement et bloquer le compte après plusieurs échecs, sauf pour les administrateurs, qui sont bloqués après 3 échecs. » Trouve quatre défauts et propose une version testable.
:::

## 5. Partitions d'équivalence et valeurs limites

:::def Partition d'équivalence
Groupe de données que le système devrait traiter de la même façon. Une valeur suffit pour la couvrir.
:::

**Exemple.** Tarif d'un musée selon l'âge entier.

```axe Cinq partitions pour l'âge
Refusé | moins de 0 | | ko
Gratuit | 0 | 11 | ok
Demi | 12 | 17 | ok
Plein | 18 | 64 | ok
Senior | 65 et plus | | ok
```

Les tests 7, 9, 40 et 70 exercent trois partitions sur cinq : **60 %**. On compte des partitions, pas des tests.

**Each Choice.** Avec plusieurs paramètres, chaque partition de chaque paramètre apparaît au moins une fois. Deux billets, quatre tarifs et trois paiements demandent au minimum 4 tests (la plus longue liste), contre 2 × 4 × 3 = 24 pour toutes les combinaisons. Ne mets qu'une partition invalide par test, pour éviter le masquage.

:::def Valeur limite
Minimum ou maximum d'une partition **ordonnée**.
:::

**Exemple.** Une quantité entière de 1 à 10. Limites : 0, 1, 10 et 11.

| Version | Éléments | Valeurs | Nombre |
|---|---|---|---|
| 2 valeurs | la limite et sa voisine d'en face | 0, 1, 10, 11 | 4 |
| 3 valeurs | la limite et ses deux voisines | -1, 0, 1, 2, 9, 10, 11, 12 | 8 |

```axe La version à 3 valeurs
Refusé | 0 et moins | | ko
Accepté | 1 | 10 | ok
Refusé | 11 et plus | | ko
-1 ! ko
0 ! ko
1 ! ok
2 ! ok
9 ! ok
10 ! ok
11 ! ko
12 ! ko
```

Les tests 1, 5 et 10 donnent 2 / 4 = 50 % à 2 valeurs et 2 / 8 = 25 % à 3 valeurs. La version à 3 valeurs trouve par exemple `x == 10` écrit à la place de `x <= 10` : seule la valeur 9 le révèle.

:::piege L'unité
Pour un prix à deux décimales, la voisine de 5,00 est 4,99. Une longueur de -1 n'existe pas et sort du calcul.
:::

:::exo 5.1 | La chambre froide | moyen
Température entière correcte de 2 à 8 degrés inclus. Donne les valeurs à 2 puis à 3 valeurs, et la couverture à 2 valeurs des tests 1, 2, 5 et 9.
:::

## 6. Tables de décision et transitions d'état

### Table de décision

Elle sert quand le résultat dépend d'une **combinaison**. Exemple : louer une voiture demande 21 ans. Avec 2 ans de permis, c'est accepté. Sinon, il faut l'assurance complète, avec un supplément. Trois conditions donnent 2 × 2 × 2 = 8 règles, réduites à quatre :

| | R1 | R2 | R3 | R4 |
|---|---|---|---|---|
| 21 ans ou plus | V | V | V | F |
| Permis de 2 ans ou plus | V | F | F | – |
| Assurance complète | – | V | F | – |
| **Accepter** | X | X | | |
| **Supplément** | | X | | |

Contrôle : 2 + 1 + 1 + 4 = 8. Couverture = colonnes exercées / colonnes **réalisables**. Une combinaison impossible sort du total.

:::astuce Ce que cache un tiret
Un tiret dit que la condition est sans effet dans la **spécification**. Le code peut se tromper et en tenir compte. Sur une règle risquée, joue plusieurs valeurs. Le TP 1 le montre.
:::

### Transitions d'état

Elles servent quand le résultat dépend de l'**histoire**.

```mermaid Note de frais
stateDiagram-v2
  direction LR
  [*] --> Brouillon
  Brouillon --> Soumise: soumettre
  Soumise --> Approuvée: approuver
  Soumise --> Rejetée: rejeter
  Rejetée --> Brouillon: corriger
```

Quatre états et quatre événements donnent 16 cases : 4 valides et 12 interdites.

| Critère | À couvrir | Tests minimaux |
|---|---|---|
| Tous les états | 4 états | 1 |
| Transitions valides (0-switch) | 4 transitions | 1 |
| Toutes les transitions | 16 cases | 13 |

Toutes les transitions garantit les transitions valides, qui garantissent tous les états. L'inverse est faux.

:::exo 6.1 | Trois couvertures | moyen
Un seul test est joué : soumettre, puis approuver. Calcule la couverture pour les trois critères.
:::

:::exo 6.2 | Table à compter | moyen
Quatre conditions vrai/faux, quatre combinaisons impossibles, neuf colonnes réalisables exercées. Quelle couverture ?
:::

## 7. Boîte blanche : instructions et branches

- **Couverture des instructions** = instructions exécutables exercées / total des instructions exécutables.
- **Couverture des branches** = branches exercées / total des branches, conditionnelles et inconditionnelles.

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

```mermaid Graphe de flot de contrôle
flowchart LR
  N1[1] --> N2{2}
  N2 -->|vrai| N3[3]
  N2 -->|faux| N4{4}
  N3 --> N4
  N4 -->|vrai| N5[5]
  N4 -->|faux| N6[6]
  N5 --> N7[7]
  N6 --> N7
```

Sept instructions et huit branches.

| Tests | Instructions | Branches |
|---|---|---|
| (600, premium) | 6 / 7 = 86 % | 5 / 8 = 62,5 % |
| et (100, premium) | 7 / 7 = 100 % | 7 / 8 = 87,5 % |
| (600, premium) et (100, standard) | 100 % | 100 % |

:::retenir La relation à connaître
- 100 % des branches garantit 100 % des instructions
- 100 % des instructions ne garantit pas 100 % des branches
- Aucune des deux ne garantit l'absence de défauts
:::

La boîte blanche ne voit pas une exigence oubliée, puisqu'il n'y a pas de code à couvrir. Elle ne voit pas non plus une valeur dangereuse sur une ligne déjà couverte, comme une division par zéro. Commence donc par la boîte noire, mesure, puis complète.

:::exo 7.1 | Le retrait | moyen
Instructions : 1 lire solde et retrait ; 2 si retrait > solde : 3 afficher « refusé » ; sinon : 4 solde = solde - retrait, puis 5 si solde < 100 : 6 afficher « solde bas » ; 7 afficher solde. Test unique : solde 1000, retrait 200. Couverture des instructions ? Des branches conditionnelles ? Nombre minimal de tests pour toutes les branches ?
:::

## 8. Expérience, exploration et ATDD

| Technique | Point de départ | Trace |
|---|---|---|
| Estimation d'erreurs, attaque par fautes | défauts connus ou probables | liste de défauts, un test par défaut |
| Test exploratoire | question ouverte | charte, notes, compte rendu |
| Liste de contrôle | points habituels | questions vérifiables une à une |

**Charte d'exemple.** Explorer le paiement avec des cartes refusées, pendant 60 minutes, afin de trouver des pertes de panier.

Une bonne **story** réunit la Carte, la Conversation et la Confirmation (3 C). Elle est Indépendante, Négociable, Valorisable, Estimable, petite (Small) et Testable : **INVEST**. Ses critères d'acceptation sont orientés scénario (Given / When / Then) ou orientés règle (liste, tableau).

```mermaid Le déroulé de l'ATDD
flowchart LR
  A[Atelier] --> B[Positifs]
  B --> C[Négatifs]
  C --> D[Non fonctionnels]
  D --> E[Développer]
```

**Exemple.** Réserver un court de tennis : 7 jours à l'avance au plus, deux réservations actives au plus, confirmation en moins de 2 secondes.

| Test | Situation | Attendu |
|---|---|---|
| Positif | 0 réservation, dans 7 jours | confirmée |
| Positif | 1 réservation, demain | confirmée |
| Négatif | 0 réservation, dans 8 jours | refus, limite indiquée |
| Négatif | 2 réservations, demain | refus, limite indiquée |
| Non fonctionnel | 0 réservation, demain | moins de 2 s |

Chaque test vient d'un critère, aucun ne sort de la story, deux tests ne vérifient pas la même chose.

:::exo 8.1 | Le bon d'achat | difficile
Story : utiliser un bon d'achat afin de payer moins. Critères : un bon par commande ; minimum de 200 dirhams ; bon expiré refusé avec un message. Écris les tests dans l'ordre conseillé et cite un test hors périmètre.
:::

## 9. Planifier, estimer et ordonner

Un **plan de test** décrit le contexte, les hypothèses, les parties prenantes, les risques, l'approche, le budget et le calendrier. Les **critères d'entrée** (Definition of Ready) disent si l'on peut commencer. Les **critères de sortie** (Definition of Done) disent si l'on a fini.

| Technique | Exemple | Résultat |
|---|---|---|
| Ratios | code et test 5:2, 250 jours de code | 250 × 2 / 5 = 100 jours |
| Extrapolation | 32, 36 et 40 heures | moyenne : 36 heures |
| Wideband Delphi | estimations individuelles, puis discussion | accord du groupe |
| Trois points | a = 8, m = 14, b = 32 | 16 heures, écart 4 |

`E = (a + 4m + b) / 6` et `SD = (b - a) / 6`

**Ordre d'exécution** : par le risque, par la couverture (totale ou additionnelle) ou par les exigences. Les dépendances passent toujours avant la priorité.

| Test | Priorité | Dépend de | Exigences |
|---|---|---|---|
| T1 | 2 | | 1, 2, 3, 4 |
| T2 | 1 | T5 | 3, 4, 5, 6, 7, 8 |
| T3 | 3 | | 1, 2, 9 |
| T4 | 1 | | 9, 10 |
| T5 | 3 | | 5, 6, 7 |

Couverture additionnelle : T2 (+6), T3 (+3), T4 (+1). On atteint 100 % en trois tests. Par priorité : T4, T5, T2, T1, T3.

```pyramide La pyramide des tests
Bout en bout | peu nombreux, lents
Intégration et services | nombre moyen
Composants | nombreux, rapides, isolés
```

```matrice Les quadrants de test
But | Face
Métier | [1] Q2 : exemples, stories, API, prototypes | [2] Q3 : exploratoire, utilisabilité, acceptation
Technique | [1] Q1 : composants | [2] Q4 : fumée, charge, sécurité
= Soutenir l'équipe | Critiquer le produit
```

:::exo 9.1 | Trois calculs | moyen
(1) a = 10, m = 13, b = 22 : estimation et écart. (2) Ratio code et test de 4:3, 160 jours de code. (3) Itérations de 20, 26 et 23 heures.
:::

## 10. Risques, suivi et défauts

:::def Risque
Événement possible dont la survenue aurait un effet négatif. Niveau de risque = combinaison de la **probabilité** et de l'**impact**.
:::

Un **risque projet** menace le déroulement (retard, budget, absence). Un **risque produit** menace la qualité et les utilisateurs (calcul faux, lenteur, faille).

| Risque (chiffres inventés) | Probabilité | Impact | Niveau |
|---|---|---|---|
| Double débit | 0,2 | 500 | 100 |
| Commande perdue | 0,1 | 800 | 80 |
| Page lente | 0,6 | 100 | 60 |
| Faute dans l'aide | 0,9 | 2 | 1,8 |

Quatre réponses : atténuer, accepter, transférer, prévoir un plan de secours.

**Piloter**, c'est mesurer. **Contrôler**, c'est agir. **Clore**, c'est archiver et apprendre. Le rapport d'avancement est régulier et sert à corriger la route. Le rapport de clôture arrive à la fin d'un jalon et dresse le bilan.

- Taux de détection : 45 défauts avant livraison, 5 après, donc 45 / 50 = 90 %.
- Densité : 50 défauts pour 20 000 lignes, donc 2,5 par millier de lignes.

:::piege La courbe plate
Moins de défauts trouvés peut vouloir dire « produit stable » ou « on a moins cherché ». Donne toujours l'effort de test avec le nombre de défauts.
:::

```mermaid Exemple de circuit d'un défaut
stateDiagram-v2
  [*] --> Ouvert
  Ouvert --> Corrigé: corriger
  Ouvert --> Rejeté: pas un défaut
  Ouvert --> Différé: plus tard
  Corrigé --> Fermé: confirmé
  Corrigé --> Ouvert: échec
```

**Un rapport utile** contient : identifiant, titre précis, date et auteur, version et environnement, étapes, résultat attendu avec sa source, résultat obtenu, sévérité, priorité, statut, références. La **sévérité** mesure l'effet, la **priorité** mesure l'urgence.

:::exo 10.1 | Rapport d'avancement | difficile
Semaine 3 sur 4. 200 cas prévus, 120 exécutés, 102 réussis, 150 attendus à cette date. Environnement arrêté deux jours, trois défauts bloquants sur le paiement. Calcule les indicateurs et écris cinq phrases pour un directeur.
:::

## 11. Configuration, outils et automatisation

La **gestion de configuration** identifie, versionne, suit et relie les éléments : logiciel, plans, scripts, données, résultats, environnement. Une **baseline** est une version approuvée, modifiée seulement par une procédure de changement. Elle permet de reproduire un ancien résultat.

| Famille d'outils | Usage |
|---|---|
| Gestion des tests | suivre exigences, cas, défauts |
| Test statique | revues et analyse du code |
| Conception et implémentation | générer cas, données, procédures |
| Exécution et couverture | jouer les tests, mesurer |
| Non fonctionnel | charge, sécurité |
| DevOps, conteneurs, collaboration | livrer, recréer un environnement, échanger |

| Bénéfices possibles | Risques possibles |
|---|---|
| Moins de répétition manuelle | Attentes irréalistes |
| Répétabilité | Entretien sous-estimé |
| Mesures objectives | Confiance excessive |
| Retour rapide | Dépendance à un éditeur, incompatibilité |

**Rentabilité** (exemple inventé, au-delà du programme). Test manuel : 1 heure. Script : 8 heures, puis 0,2 heure par exécution. `n = 8 + 0,2n`, donc **n = 10 exécutions**.

```courbe Effort cumulé en heures
Exécutions | Heures
0 | 5 | 10 | 15 | 20
Manuel | 0 | 5 | 10 | 15 | 20
Automatisé | 8 | 9 | 10 | 11 | 12
```

:::exo 11.1 | Automatiser ? | moyen
Un test de 30 minutes est joué 100 fois par an. Son script coûte 20 heures, puis 6 minutes par exécution. Quel est le seuil ? Que décides-tu ?
:::

## 12. Examen blanc, méthode et corrigés

### Méthode

1. Premier passage : réponds, ou mets une réponse provisoire et marque la question.
2. Repère les mots NE PAS, LE PLUS, DEUX.
3. Réponds selon le syllabus, pas selon ton entreprise.
4. Second passage : reviens sur les questions marquées.
5. Après chaque examen blanc, note la cause de l'erreur : mot inconnu, mauvaise lecture, calcul faux, hésitation.

| Score | Conseil (seul le seuil de 26 est officiel) |
|---|---|
| 34 à 40 | bonne marge |
| 26 à 33 | reprendre les deux chapitres les plus faibles |
| 0 à 25 | revoir le cours avant de s'inscrire |

### Mini-examen (questions inventées)

:::exo 12.1 | Six questions | moyen
1. Un texte faux dans une exigence est : A. une erreur ; B. un défaut ; C. une défaillance.
2. Rejouer le cas qui avait échoué après une correction : A. régression ; B. confirmation ; C. fumée.
3. Mot de passe de 8 à 20 caractères, déjà testés 7, 8, 20 et 21. À ajouter pour la version à 3 valeurs : A. 9 et 19 ; B. 6 et 22 ; C. 6, 9, 19 et 22.
4. 100 % des instructions garantit : A. 100 % des branches ; B. zéro défaut ; C. aucun des deux.
5. a = 6, m = 9, b = 24 : A. 13 et 3 ; B. 11 et 3 ; C. 11 et 18.
6. Un effort d'entretien sous-estimé est : A. un bénéfice de l'automatisation ; B. un risque de l'automatisation ; C. un critère d'entrée.
:::

### Corrigés

:::sol 2.1
(1) Clôture. (2) Analyse. (3) Contrôle : c'est une décision. (4) Exécution. (5) Implémentation : on fabrique les données.
:::

:::sol 3.1
(1) Composants, non fonctionnel. (2) Acceptation, fonctionnel. (3) Intégration de systèmes, fonctionnel : la banque est un système externe.
:::

:::sol 4.1
« Rapidement » et « plusieurs » ne se mesurent pas ; « sauf » contredit la suite ; deux exigences sont mélangées ; le déblocage manque. Version possible : « Le compte est bloqué 15 minutes après 5 échecs consécutifs, ou 3 pour un administrateur. » et, à part, « La réponse à la connexion arrive en moins de 2 secondes. »
:::

:::sol 5.1
Limites : 1, 2, 8, 9. À 2 valeurs : 1, 2, 8, 9. À 3 valeurs : 0, 1, 2, 3, 7, 8, 9, 10. Les tests 1, 2, 5, 9 touchent 3 limites sur 4, soit 75 %. La valeur 5 n'est au bord de rien.
:::

:::sol 6.1
États : 3 / 4 = 75 %. Transitions valides : 2 / 4 = 50 %. Toutes les transitions : 2 / 16 = 12,5 %.
:::

:::sol 6.2
16 colonnes moins 4 impossibles donnent 12. 9 / 12 = 75 %. Diviser par 16 est l'erreur fréquente.
:::

:::sol 7.1
Instructions 1, 2, 4, 5, 7 : 5 / 7 = 71 %. Branches conditionnelles : 2 / 4 = 50 %. Il faut 3 tests : refus, solde bas, retrait normal. Un refus n'atteint jamais la seconde décision.
:::

:::sol 8.1
Positif : bon valide, 200,00, réduction appliquée. Négatifs : 199,99 refusé ; second bon refusé ; bon expiré refusé avec un message. Hors périmètre : rembourser un bon non utilisé.
:::

:::sol 9.1
(1) (10 + 52 + 22) / 6 = 14, écart 12 / 6 = 2. (2) 160 × 3 / 4 = 120 jours. (3) 69 / 3 = 23 heures.
:::

:::sol 10.1
Exécution : 120 / 200 = 60 %, contre 75 % prévus. Réussite : 102 / 120 = 85 % des cas exécutés. Le rapport cite la cause du retard, les trois défauts bloquants, l'effet sur le critère de sortie, et finit par une décision datée.
:::

:::sol 11.1
Gain par exécution : 30 - 6 = 24 minutes, soit 0,4 heure. Seuil : 20 / 0,4 = 50 exécutions, environ six mois. On automatise, en surveillant l'entretien réel.
:::

:::sol 12.1
1 B, 2 B, 3 C, 4 C, 5 B, 6 B. Pour la 3, les limites 7 et 21 ont aussi leurs voisines. Pour la 5, (6 + 36 + 24) / 6 = 11 et 18 / 6 = 3.
:::
