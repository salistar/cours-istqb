# 11. Gestion de configuration, outils et automatisation
> Savoir reproduire un résultat ancien, choisir une famille d'outils et calculer quand l'automatisation devient rentable.

=== titre | Configuration, outils, automatisation
Reproduire, outiller, et ne pas se laisser éblouir
@@ Ici Idriss Kriouile, Tech Lead Automation et QA. L'automatisation est mon métier, et c'est justement pour cela que je veux te parler aussi de ses limites. Dans ce module, nous terminons le chapitre cinq avec la gestion de configuration, puis nous voyons le chapitre six : les outils.

=== points | Un cas d'école : « ça marchait en janvier »
- Un client dit : ce test passait en janvier
- En avril, il échoue
- Quelle version du logiciel ?
- Quelles données, quel environnement, quel script ?
@@ Commençons par une situation imaginaire, mais que toute équipe finit par rencontrer. Un client affirme qu'une fonction marchait en janvier. Il a même gardé une capture d'écran.
@@ En avril, le même test échoue. Est-ce une régression, un changement de règle, ou une donnée différente ?
@@ Tu cherches la version du logiciel installée en janvier. Personne ne l'a notée, et la machine a été mise à jour depuis.
@@ Tu cherches les données et le script de l'époque. Le script a été modifié dix fois, sans historique. Conclusion : tu ne peux rien prouver. Il a manqué une activité, la gestion de configuration.

=== definition | La gestion de configuration
Gestion de configuration
Discipline qui identifie, versionne, suit et relie tous les éléments utiles au test et au produit.
Exemple : script de test en version 14, relié au logiciel en version 4.2.1.
@@ La gestion de configuration donne une identité à chaque chose. Le logiciel testé, bien sûr, mais aussi les plans, les cas, les scripts, les données, les résultats et l'environnement.
@@ Chaque élément a un identifiant unique et une version. Ses changements sont suivis, et ses liens avec les autres éléments sont connus.
@@ Quand un ensemble est approuvé, on parle de baseline, ou configuration de référence. On ne la modifie plus que par une procédure de changement. Et surtout, on peut y revenir pour reproduire un ancien résultat.

=== schema | Reproduire un résultat ancien
```mermaid
flowchart LR
  R["Résultat de janvier"] --> L["Logiciel 4.2.1"]
  R --> S["Script version 14"]
  R --> D["Données version 3"]
  R --> E["Environnement décrit"]
  L --> N["Rejouer à l'identique"]
  S --> N
  D --> N
  E --> N
```
@@[R] Avec une bonne gestion de configuration, l'histoire change complètement. Le résultat de janvier porte une référence. Il dit avec quoi il a été obtenu.
@@[L,S,D,E,N] On retrouve la version du logiciel, celle du script, celle des données, et la description de l'environnement. On rejoue. Si le test passe avec l'ancienne version et échoue avec la nouvelle, on sait que le comportement a changé. On peut même chercher quel changement en est la cause.
@@ En pratique, on range scripts et données dans un outil de gestion de versions comme Git, et la chaîne d'intégration note les versions toute seule. Tu n'as presque rien à écrire à la main.

=== tableau | Les familles d'outils
| Famille | Exemple d'usage |
|---|---|
| Gestion des tests | relier exigences, cas et défauts |
| Test statique | trouver une variable sans valeur |
| Conception et préparation | générer des données |
| Exécution et couverture | rejouer 300 tests la nuit |
| Test non fonctionnel | simuler 5000 utilisateurs |
| DevOps et environnements | recréer un serveur en minutes |
@@[1] Passons aux outils. Le programme ne cite aucune marque. Il te demande de connaître des familles et leur usage. Les outils de gestion suivent les exigences, les tests, les défauts et les versions.
@@[2,3] Les outils de test statique aident les revues et analysent le code sans l'exécuter. Les outils de conception et d'implémentation aident à générer des cas, des procédures ou des données.
@@[4] Les outils d'exécution rejouent les tests et mesurent la couverture. C'est à eux que l'on pense quand on dit automatisation.
@@[5,6] Les outils non fonctionnels font ce qu'un humain ne peut pas faire, comme cinq mille connexions en même temps. Les outils DevOps, les machines virtuelles et les conteneurs livrent vite des environnements identiques. Ajoute les outils de collaboration, et même le tableur, s'il aide à tester.

=== schema | Les outils dans une chaîne de livraison
```mermaid
flowchart LR
  G["Gestion de versions"] --> S["Analyse statique"]
  S --> C["Tests et couverture"]
  C --> E["Environnement recréé"]
  E --> N["Tests non fonctionnels"]
  N --> R["Rapport partagé"]
```
@@ Dans une équipe moderne, ces outils ne sont pas isolés. Ils forment une chaîne. J'ai moi-même intégré des tests dans Jenkins et dans GitLab CI, deux outils qui lancent ce genre de chaîne.
@@[G,S] Tout part de la gestion de versions. Un nouveau code arrive, l'analyse statique le lit en premier, car elle est rapide.
@@[C,E,N] Les tests s'exécutent ensuite, et la couverture est mesurée au passage. Puis on recrée un environnement propre, et on lance les tests plus longs, par exemple une petite charge.
@@[R] À la fin, le rapport arrive là où l'équipe discute. Si une étape échoue, la chaîne s'arrête, et personne ne livre par accident.

=== quiz | Quelle famille d'outils ?
Une équipe veut repérer du code jamais atteint, sans lancer l'application. Quelle famille ?
A. Exécution des tests
B. Test statique
C. Test non fonctionnel
D. Collaboration
Réponse : B
@@ Question. Une équipe veut repérer du code jamais atteint, sans lancer l'application. Quelle famille d'outils choisir : exécution, test statique, test non fonctionnel ou collaboration ?
@@ Un groupe de mots de l'énoncé donne la réponse. Trouve-le.
@@ Réponse B, un outil de test statique, à cause des mots : sans lancer l'application. Un outil d'exécution aurait besoin de faire tourner le code. Un outil non fonctionnel mesure la charge ou la sécurité en marche. Un outil de collaboration sert à échanger.

=== comparaison | Bénéfices et risques de l'automatisation
## Bénéfices possibles
- Moins de répétition manuelle
- Même exécution à chaque fois
- Mesures objectives
- Retour plus rapide
## Risques possibles
- Attentes irréalistes
- Entretien sous-estimé
- Confiance aveugle
- Dépendance à un éditeur
@@[g] Un outil ne garantit rien par lui-même. L'examen te demande de distinguer les bénéfices des risques. L'outil rejoue sans se fatiguer, toujours de la même façon. Il mesure, il donne une réponse en quelques minutes, et il libère du temps pour concevoir de meilleurs tests.
@@[d] En face, on croit parfois que tout sera automatique en un mois. On oublie que les scripts s'entretiennent. On regarde le voyant vert sans réfléchir.
@@[d] Il y a aussi des risques extérieurs : un éditeur qui disparaît, un projet libre abandonné, un outil incompatible avec ta plateforme ou avec une norme.

=== points | Le piège de l'automatisation
- Un script vérifie seulement ce qu'on lui a demandé
- Il ne remarque pas un écran devenu illisible
- Un test instable détruit la confiance
- Un test toujours vert doit être vérifié lui aussi
@@ J'insiste sur un point, parce qu'il coûte cher en pratique : la confiance excessive. Un script compare un total avec une valeur attendue. Si le reste de la page est vide, il ne dira rien.
@@ Un humain, lui, voit tout de suite que quelque chose est bizarre. Voilà pourquoi le test manuel et l'exploration restent nécessaires.
@@ Un test instable passe un jour et échoue le lendemain, sans changement. L'équipe finit par ignorer les échecs, y compris les vrais.
@@ Et un test qui ne peut jamais échouer ne sert à rien. Vérifie de temps en temps qu'il devient rouge quand tu introduis volontairement une erreur. C'est exactement ce que font nos TP.

=== points | Reconnaître un test instable
- Il échoue, puis passe, sans aucun changement
- Causes : attente trop courte, données partagées, ordre
- Isoler, comprendre, réparer ou supprimer
@@ Prenons un moment pour ces tests instables, car tu en rencontreras. Le signe est simple : même code, même test, deux résultats différents.
@@ Les causes habituelles sont une page plus lente que prévu, deux tests qui modifient le même client, ou un test qui dépend de celui d'avant.
@@ Ne te contente pas de relancer jusqu'au vert. Sors ce test de la suite principale, cherche la cause, puis répare-le ou supprime-le.

=== points | Calculer le seuil de rentabilité
- À la main : 1 heure par exécution
- Automatiser : 8 heures une seule fois
- Entretien : 0,2 heure par exécution
- n = 8 + 0,2n, donc n = 10 exécutions
@@ Quand l'automatisation devient-elle rentable ? Ce calcul dépasse le programme de base, mais tu en auras besoin en entreprise. Les chiffres sont inventés. Un test manuel prend une heure à chaque fois.
@@ Écrire le script demande huit heures, une seule fois. C'est l'investissement de départ, à payer avant le premier gain.
@@ Chaque exécution coûte encore zéro virgule deux heure, soit douze minutes, pour lire les résultats et entretenir le script. C'est la partie que l'on oublie toujours.
@@ On cherche le nombre d'exécutions où les deux coûts sont égaux. Chaque exécution fait gagner zéro virgule huit heure. Huit divisé par zéro virgule huit donne dix. À partir de la onzième exécution, on gagne du temps.

=== tableau | L'effort cumulé, chiffre par chiffre
| Exécutions | À la main | Automatisé |
|---|---|---|
| 0 | 0 h | 8 h |
| 5 | 5 h | 9 h |
| 10 | 10 h | 10 h |
| 20 | 20 h | 12 h |
@@[1,2] Regardons le même calcul dans un tableau. Au départ, l'automatisation est en retard de huit heures. C'est l'investissement. Après cinq exécutions, elle est encore plus chère. Si l'écran disparaît à ce moment-là, tu as perdu du temps.
@@[3,4] À dix, c'est l'égalité. À vingt, tu as gagné huit heures. Une suite rejouée chaque nuit atteint vingt exécutions en moins d'un mois. Un test joué deux fois par an n'y arrivera qu'en dix ans.

=== schema | Automatiser ou non ?
```mermaid
flowchart LR
  A{"Rejoué souvent ?"} -->|"non"| M["Rester manuel"]
  A -->|"oui"| B{"Écran ou règle stable ?"}
  B -->|"non"| W["Attendre, ou tester l'API"]
  B -->|"oui"| C{"Résultat vérifiable ?"}
  C -->|"non"| M
  C -->|"oui"| O["Automatiser"]
```
@@[A] Le calcul ne suffit pas. Pose-toi trois questions, dans cet ordre. Le test est-il rejoué souvent ? Un contrôle fait une fois par an reste manuel.
@@[B,W] L'objet est-il stable ? Si l'écran change chaque semaine, le script cassera chaque semaine. Attends un peu, ou teste la règle plus bas, par l'interface entre programmes que l'on appelle API.
@@[C,M,O] Le résultat est-il vérifiable par une machine ? Un montant, oui. Le plaisir d'un nouvel utilisateur, non. Trois oui, et tu peux automatiser. Commence par la régression des fonctions les plus risquées.

=== points | Introduire un outil sans se tromper
- Partir d'un besoin, pas d'une démonstration
- Essayer sur un petit projet pilote
- Former les personnes et fixer des règles simples
- Mesurer, puis étendre ou arrêter
@@ Comment faire entrer un nouvel outil dans une équipe ? Ces conseils viennent du bon sens du métier. Pars d'une phrase claire. Par exemple : la régression prend trois jours, et nous voulons une demi-journée. Sans besoin, l'outil restera dans un tiroir.
@@ Fais un essai court, sur un vrai morceau du produit, avec les personnes qui l'utiliseront.
@@ Prévois la formation et des règles : où ranger les scripts, comment les nommer, qui les répare.
@@ Après quelques semaines, compare avec l'objectif du départ. Si le gain n'est pas là, il vaut mieux arrêter que s'obstiner. Un bon responsable sait présenter ces deux issues.

=== comparaison | Un test rapide et un test durable
## Script vite écrit
- Données en dur
- Dépend du test précédent
- Vérifie seulement la page
- Message d'échec obscur
## Script entretenu
- Données créées par le test
- Peut tourner seul
- Vérifie le résultat métier
- Message d'échec clair
@@[g] Le coût d'entretien n'est pas une fatalité. Il dépend de la façon d'écrire. À gauche, un script fait en une heure. Il utilise un client qui existe aujourd'hui dans la base. Demain, quelqu'un le supprime, et tout échoue.
@@[d] À droite, le test crée ses propres données. On peut le lancer seul, dans n'importe quel ordre. Il vérifie que la commande est enregistrée, pas seulement que la page s'ouvre.
@@[d] Et quand il échoue, son message dit : montant attendu neuf cents, obtenu mille. Le diagnostic est immédiat. Les cours d'automatisation reviennent en détail sur ces pratiques.

=== exercice | Trois candidats à l'automatisation
- a. Régression de 30 minutes, jouée 100 fois par an
- a. 20 heures d'écriture, 6 minutes par exécution
- b. Un écran qui change chaque semaine
- c. L'avis de nouveaux utilisateurs sur un parcours
@@ À toi de décider. Premier candidat : un test de régression de trente minutes, joué cent fois par an. L'automatiser coûte vingt heures, puis six minutes à chaque exécution.
@@ Deuxième candidat : un écran qui change chaque semaine. Troisième : l'avis de nouveaux utilisateurs sur un parcours.
@@ Mets la vidéo en pause. Calcule le seuil du premier, puis donne ta décision pour chacun.

=== points | Correction de l'exercice
- a. Gain : 24 minutes par exécution, soit 0,4 heure
- a. 20 / 0,4 = 50 exécutions : on automatise
- b. Attendre la stabilité, ou tester la règle par l'API
- c. Rester humain : un avis ne se vérifie pas par script
@@ Pour le premier, trente minutes moins six font vingt-quatre minutes gagnées, c'est-à-dire zéro virgule quatre heure.
@@ Vingt divisé par zéro virgule quatre donne cinquante. Le seuil est atteint en six mois environ. On automatise, avec un risque à surveiller : l'entretien réel.
@@ Pour le deuxième, on attend, ou on descend d'un niveau pour tester la règle de calcul.
@@ Pour le troisième, on garde des humains. Un outil peut enregistrer la session, mais il ne donnera pas l'avis.

=== points | À retenir
- Configuration : identifier, versionner, relier, reproduire
- Une famille d'outils pour chaque activité
- L'outil aide, il ne remplace pas la réflexion
- Compter l'entretien, pas seulement l'écriture
@@ Résumons. Sans gestion de configuration, un ancien résultat ne prouve rien, car personne ne peut le reproduire dans les mêmes conditions.
@@ Les outils couvrent toutes les activités de test, de la planification à la clôture, et pas seulement l'exécution des scripts.
@@ Leurs bénéfices sont réels, leurs risques aussi. L'examen te demandera de les séparer.
@@ Et l'automatisation est un investissement, avec un entretien à compter. Tu as maintenant vu les six chapitres du programme. Dans le dernier module, on se met en condition : un examen blanc inventé, une méthode pour gérer ton temps, et un plan pour les jours qui restent.
