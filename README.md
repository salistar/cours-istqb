# Certification ISTQB Foundation (CTFL v4.0)

**Auteur : Idriss Kriouile, Tech Lead Automation et QA chez ALTEN, ingénieur QA senior.**

Cours vidéo en français : douze modules, un support de cours, quatre TP. On part de zéro et on couvre les six chapitres du programme CTFL v4.0.

> Cours indépendant, non accrédité par l'ISTQB. Toutes les questions et tous les exemples sont inventés. Aucune question réelle d'examen n'est reproduite. Lis aussi le syllabus officiel, gratuit.


[![Couverture du cours](support/couverture.jpg)](https://salistar.com/formation/istqb)

- **Suivre le cours en ligne** : https://salistar.com/formation/istqb
- **Support écrit** : [PDF, 20 pages](support/cours-istqb.pdf)
- **Travaux pratiques et corrigés** : [archive ZIP](support/tp-istqb.zip) ou dossier [tp](tp)
- **Vidéos** : 12 modules, 2 h 04 au total, dans la [publication « videos »](../../releases/tag/videos), sous-titres dans [sous-titres](sous-titres)

## Programme

| N° | Module | Objectif |
|---|---|---|
| 1 | Pourquoi tester : l'examen et les fondamentaux | Comprendre l'examen CTFL v4.0, définir le test et maîtriser la chaîne erreur, défaut, défaillance ainsi que les sept principes. |
| 2 | Le processus de test, ses produits et ses rôles | Savoir nommer chaque activité de test, ce qu'elle produit, qui la porte et à quoi sert la traçabilité. |
| 3 | Tester dans le cycle de vie du logiciel | Placer les tests dans un cycle en V, agile ou DevOps, et distinguer niveaux de test, types de test, confirmation, régression et maintenance. |
| 4 | Le test statique et les revues | Trouver des défauts sans exécuter le logiciel, choisir le bon type de revue et connaître chaque rôle. |
| 5 | Partitions d'équivalence et valeurs limites | Concevoir peu de tests mais les bons, et calculer une couverture par partitions puis par valeurs limites à deux et trois valeurs. |
| 6 | Tables de décision et transitions d'état | Construire et réduire une table de décision, lire un diagramme d'états et calculer trois couvertures différentes. |
| 7 | Boîte blanche : instructions et branches | Calculer la couverture des instructions et des branches, et savoir ce que cent pour cent garantit vraiment. |
| 8 | Expérience, exploration et ATDD | Utiliser l'estimation d'erreurs, le test exploratoire et les listes de contrôle, puis écrire des tests d'acceptation à partir d'une story. |
| 9 | Planifier, estimer et ordonner les tests | Lire un plan de test, estimer un effort avec quatre méthodes et choisir l'ordre d'exécution, calculs à l'appui. |
| 10 | Risques, suivi et gestion des défauts | Évaluer un risque, choisir une réponse, lire des métriques sans se tromper et écrire un rapport de défaut utile. |
| 11 | Gestion de configuration, outils et automatisation | Savoir reproduire un résultat ancien, choisir une famille d'outils et calculer quand l'automatisation devient rentable. |
| 12 | Examen blanc et méthode | S'entraîner sur des questions inventées, gérer ses soixante minutes et bâtir un plan de révision réaliste. |

## Comment suivre

1. Regarde un module, papier et crayon en main. Mets en pause à chaque exercice.
2. Relis le chapitre du même numéro dans `cours.md`.
3. Fais le TP indiqué ci-dessous.
4. Après le module 12, passe des examens blancs complets de 40 questions en 60 minutes.

## Travaux pratiques

Python 3.9 ou plus suffit, sans installation supplémentaire. Le TP 4 utilise aussi un tableur. Le code a été exécuté avec Python 3.11 sous Windows.

| TP | Sujet | Après le module |
|---|---|---|
| [1](tp/tp-1-limites-et-decision.md) | Partitions, limites, table de décision | 6 |
| [2](tp/tp-2-transitions-etat.md) | Transitions d'état | 6 |
| [3](tp/tp-3-couverture-du-code.md) | Couverture des instructions et des branches | 7 |
| [4](tp/tp-4-gestion-des-tests.md) | Risques, estimation, ordre, métriques | 10 |

Les programmes de `tp/projet/depart` contiennent des défauts **volontaires** : les tests doivent les trouver.

## Structure

```text
istqb/
├── modules/        texte et diapositives des 12 vidéos
├── tp/             énoncés des TP
│   └── projet/     depart (à compléter) et solution
├── cours.md        support de cours
├── lexique.txt     prononciation pour la voix de synthèse
└── infos.json      description du cours
```

## Crédits

Cours conçu par Idriss Kriouile, Ingénieur QA Senior, Test Automation et Qualité en CI/CD, aujourd'hui Tech Lead Automation & QA chez ALTEN. Textes préparés avec l'aide d'outils d'IA. Narration en voix de synthèse Kokoro, entraînée sur la voix française SIWIS (CC BY 4.0). Sous-titres synchronisés avec Whisper.

Cours indépendant, non accrédité par l'ISTQB. Aucun texte du syllabus officiel n'est recopié.
