# 6. Tables de décision et transitions d'état
> Construire et réduire une table de décision, lire un diagramme d'états et calculer trois couvertures différentes.

=== titre | Tables de décision et transitions
Quand le résultat dépend d'une combinaison ou d'une histoire
@@ Ici Idriss Kriouile, Tech Lead Automation et QA. Les partitions regardent une donnée à la fois. Mais que faire quand plusieurs conditions se combinent ? Et quand la même action donne un résultat différent selon ce qui s'est passé avant ? Ce module répond aux deux questions.

=== definition | La table de décision
Table de décision
Tableau qui associe chaque combinaison de conditions aux actions attendues. Chaque colonne est une règle.
Exemple : permis récent et assurance prise, donc accord avec supplément.
@@ Une table de décision sert quand le résultat dépend d'une combinaison. Remises, droits d'accès, crédits, assurances : les règles métier sont pleines de ces cas.
@@ En haut, on écrit les conditions. En bas, on écrit les actions. Chaque colonne représente une règle, et chaque règle devient au moins un test.
@@ Son grand mérite est de montrer ce que personne n'a dit. Une colonne sans réponse, c'est une question à poser au métier, avant d'écrire du code.

=== points | Notre exemple : louer une voiture
- Il faut avoir au moins 21 ans
- Permis depuis 2 ans ou plus : accord
- Permis plus récent : assurance complète obligatoire
- Avec cette assurance : accord avec supplément
@@ Voici une règle de location, un cas d'école que l'on retrouve dans le TP. Le client doit avoir au moins vingt et un ans. Sinon, c'est non.
@@ S'il a son permis depuis au moins deux ans, on accepte. Il n'a pas besoin de prendre l'assurance complète.
@@ S'il l'a depuis moins longtemps, on accepte seulement s'il prend l'assurance complète.
@@ Dans ce dernier cas, il paie un supplément. Nous avons donc trois conditions : l'âge, le permis et l'assurance. Et deux actions : accepter, et ajouter un supplément.

=== tableau | La table complète : huit règles
| Âge 21 et + | Permis 2 ans et + | Assurance | Résultat |
|---|---|---|---|
| oui | oui | oui | accord |
| oui | oui | non | accord |
| oui | non | oui | accord + supplément |
| oui | non | non | refus |
| non | oui | peu importe | refus |
| non | non | peu importe | refus |
@@ Combien de règles au départ ? Chaque condition double le nombre. Trois conditions, donc deux fois deux fois deux, soit huit règles. J'ai tourné la table pour l'écran : ici, une règle est une ligne.
@@[1,2,3] Un client assez âgé, avec un permis ancien : accord, qu'il prenne l'assurance ou non. Avec un permis récent et l'assurance : accord, avec un supplément.
@@[4,5,6] Avec un permis récent et sans assurance : refus. Avant vingt et un ans, c'est toujours non. Chacune de ces deux lignes regroupe déjà deux règles, avec et sans assurance. Quatre lignes simples et deux lignes doubles, cela fait bien huit.

=== tableau | La table réduite : quatre règles
| Règle | Âge | Permis | Assurance |
|---|---|---|---|
| R1 : accord | oui | oui | sans effet |
| R2 : accord + supplément | oui | non | oui |
| R3 : refus | oui | non | non |
| R4 : refus | non | sans effet | sans effet |
@@ On peut simplifier. Quand une condition ne change rien au résultat, on fusionne les règles. J'écris sans effet. À l'examen, tu verras plutôt un tiret.
@@[1,4] Pour un permis ancien, l'assurance n'a pas d'effet. Deux règles deviennent une seule. Pour un client trop jeune, ni le permis ni l'assurance ne comptent. Quatre règles deviennent une seule.
@@[2,3] Les deux autres règles restent telles quelles. Vérifie toujours ta réduction en comptant. La première couvre deux règles, la deuxième une, la troisième une, la quatrième quatre. Deux plus un plus un plus quatre, cela donne huit. Le compte est bon.

=== points | La couverture d'une table
- Colonnes exercées / colonnes réalisables
- Deux tests sur la table réduite : 2 sur 4, soit 50 %
- Une combinaison impossible sort du calcul
- Mineur et senior à la fois : impossible
@@ La couverture se calcule sur les règles, donc sur les colonnes dans la forme classique. On divise les colonnes exercées par les colonnes réalisables, c'est-à-dire possibles dans la vraie vie.
@@ Tu testes un client de trente ans avec cinq ans de permis, puis un client de dix-neuf ans. Tu as touché la première et la quatrième règle. Deux sur quatre, cinquante pour cent.
@@ Certaines combinaisons ne peuvent pas exister. On les retire du total avant de diviser.
@@ Par exemple, une personne ne peut pas être mineure et senior. Avec quatre conditions, tu pars de seize colonnes. Si trois sont impossibles, il en reste treize. Neuf colonnes exercées donnent neuf sur treize, environ soixante-neuf pour cent.

=== exercice | La bibliothèque
- On prête un livre si l'adhérent est à jour et sans retard
- Un enseignant à jour peut emprunter malgré un retard
- Il reçoit alors un avertissement
- Construis la table complète, puis la table réduite
@@ Construisons une table à partir d'un texte. Une bibliothèque prête un livre si l'adhérent est à jour de cotisation et n'a pas de livre en retard.
@@ Un enseignant à jour peut emprunter même avec un retard, mais il reçoit un avertissement.
@@ Mets la vidéo en pause. Trouve les trois conditions, compte les règles, puis réduis la table.

=== tableau | Correction de la bibliothèque
| À jour | Retard | Enseignant | Résultat |
|---|---|---|---|
| oui | non | sans effet | prêt |
| oui | oui | oui | prêt + avertissement |
| oui | oui | non | refus |
| non | sans effet | sans effet | refus |
@@ Les trois conditions sont : être à jour, avoir un retard, être enseignant. Huit règles au départ, et quatre après réduction.
@@[1,2,3] Sans retard, le métier de l'adhérent ne change rien. Cette règle en couvre deux. Avec un retard, l'enseignant obtient le livre et un avertissement, les autres un refus.
@@[4] Sans cotisation, c'est toujours non. Cette règle en couvre quatre. Deux, plus un, plus un, plus quatre : le compte est bon.

=== terminal | Un piège de la table réduite
```console
PS> python test_regles.py TestDecision
[...]
FAIL: test_table_complete [...] (age=19, permis=2, assurance=True)
[...]
AssertionError: 'accord' != 'refus'
[...]
FAIL: test_table_complete [...] (age=19, permis=1, assurance=True)
[...]
AssertionError: 'accord avec supplément' != 'refus'
```
@@ Regarde ce que donne le TP, sur un programme qui contient un défaut volontaire. J'ai raccourci l'affichage avec des points de suspension.
@@[3,5,7,9] Un client de dix-neuf ans avec l'assurance obtient un accord. C'est faux, il est trop jeune. Avec un permis d'un an, même problème : le programme accepte, avec un supplément.
@@ Si tu ne joues que la table réduite, avec un seul client de dix-neuf ans sans assurance, tu ne vois rien. La table dit que l'assurance est sans effet, mais le code, lui, en tient compte. Sur une règle risquée, joue donc plusieurs valeurs pour chaque condition dite sans effet.

=== definition | Le test de transitions d'état
Transition d'état
Passage d'un état à un autre, déclenché par un événement, parfois sous une condition.
Exemple : une note de frais soumise devient approuvée.
@@ Changeons de problème. Parfois, le résultat dépend de l'histoire. Le bouton approuver n'a pas le même effet sur une note brouillon et sur une note soumise.
@@ Un état est une situation qui dure : brouillon, soumise, approuvée. Un événement, comme un clic, fait passer d'un état à l'autre. Ce passage s'appelle une transition.
@@ Une transition peut avoir une condition de garde, par exemple : seulement si le montant est inférieur à cinq mille dirhams. Elle peut aussi déclencher une action, comme l'envoi d'un message.

=== schema | La note de frais
```mermaid
stateDiagram-v2
  direction LR
  [*] --> Brouillon
  Brouillon --> Soumise: soumettre
  Soumise --> Approuvée: approuver
  Soumise --> Rejetée: rejeter
  Rejetée --> Brouillon: corriger
```
@@ Voici le modèle que nous utiliserons jusqu'à la fin du module. Suis le trajet avec moi. L'employé crée une note : elle est en brouillon. Il la soumet : elle devient soumise.
@@ Son responsable peut l'approuver, et l'histoire s'arrête là. Il peut aussi la rejeter. Une note rejetée peut être corrigée. Elle redevient alors un brouillon, et on recommence.
@@ Compte les éléments. Il y a quatre états : brouillon, soumise, approuvée et rejetée. Il y a quatre flèches entre ces états, donc quatre transitions valides. La flèche de départ n'en fait pas partie.

=== tableau | La table d'états
| État | soumettre | approuver | rejeter ou corriger |
|---|---|---|---|
| Brouillon | Soumise | vide | vide, vide |
| Soumise | vide | Approuvée | Rejetée, vide |
| Rejetée | vide | vide | vide, Brouillon |
| Approuvée | vide | vide | vide, vide |
@@ Le diagramme montre ce qui est permis. La table d'états montre aussi ce qui est interdit. Chaque ligne est un état, chaque événement a sa case. Pour gagner de la place, j'ai réuni les deux derniers événements dans une colonne.
@@[1,2] Depuis brouillon, un seul événement est prévu : soumettre. Les trois autres cases sont vides, donc invalides. Depuis soumise, deux événements sont prévus : approuver et rejeter.
@@[3,4] Depuis rejetée, un seul : corriger. Depuis approuvée, aucun. Quatre états fois quatre événements donnent seize cases. Quatre sont remplies, douze sont vides. Il y a donc quatre transitions valides et douze invalides.

=== schema | Trois critères de couverture
```mermaid
flowchart LR
  A["Toutes les transitions"] -->|"garantit"| B["Transitions valides"]
  B -->|"garantit"| C["Tous les états"]
```
@@[C] Le programme demande de connaître trois critères, du plus fort au plus faible. Tous les états : chaque état est visité au moins une fois. C'est le plus faible, car on peut visiter chaque état sans emprunter chaque flèche.
@@[B] Les transitions valides, que l'on appelle aussi zéro switch : chaque flèche est empruntée. C'est le critère le plus utilisé.
@@[A] Toutes les transitions : chaque flèche valide est empruntée, et chaque transition interdite est tentée. Pour un logiciel critique, ce devrait être un minimum. Le plus fort garantit les plus faibles, jamais l'inverse. C'est une question classique.

=== points | Combien de tests faut-il ?
- Un seul test couvre les 4 transitions valides
- Soumettre, rejeter, corriger, soumettre, approuver
- Plus 12 tests, un par transition interdite
- Total pour toutes les transitions : 13 tests
@@ Combien de tests faut-il pour notre note de frais ? Moins que tu ne le penses, puis plus que tu ne le penses. Pour les transitions valides, un seul test suffit, car il peut enchaîner les flèches.
@@ Il soumet la note, la fait rejeter, la corrige, la soumet de nouveau, puis la fait approuver. Les quatre flèches y passent, et les quatre états aussi.
@@ Pour les interdites, on fait un test par case vide. Si l'on en mettait deux dans le même test, la première pourrait masquer la seconde.
@@ Un plus douze, cela fait treize tests. Heureusement, une petite boucle dans le code peut les générer.

=== code | Générer les tests interdits
```python
for etat, chemin in CHEMINS.items():
    for evenement in EVENEMENTS:
        if (etat, evenement) in VALIDES:
            continue
        with self.subTest(etat=etat, evenement=evenement):
            note = NoteFrais()
            for pas in chemin:
                getattr(note, pas)()
            with self.assertRaises(TransitionInterdite):
                getattr(note, evenement)()
            self.assertEqual(note.etat, etat)
```
@@ Voici cette boucle, extraite de la solution du deuxième TP. Tu n'as pas besoin de tout retenir, suis seulement l'idée.
@@[1-4,6-8] On parcourt chaque état et chaque événement, et on saute les quatre couples valides. On crée une note neuve, puis on l'amène dans l'état voulu.
@@[9-10,11] On tente l'événement interdit, et on exige un refus. Enfin, on vérifie que l'état n'a pas bougé. Un refus qui change quand même la donnée serait aussi un défaut.

=== terminal | La transition interdite acceptée
```console
PS> python test_note_frais.py TestTransitionsInvalides
F
======================================================================
FAIL: test_les_douze_cases_vides [...] (etat='Rejetée', evenement='approuver')
----------------------------------------------------------------------
[...]
AssertionError: TransitionInterdite not raised
[...]
Ran 1 test in 0.001s

FAILED (failures=1)
```
@@[4] Dans le deuxième TP, une boucle essaie les douze cases vides. Voici le résultat, un peu raccourci. Le programme a accepté d'approuver une note déjà rejetée. L'état et l'événement sont écrits dans le message.
@@[7] Le test attendait un refus, et ce refus n'est pas venu. Le parcours normal, lui, passait au vert. Un utilisateur aurait donc pu faire payer une dépense refusée. C'est pour cela que l'on teste aussi ce qui ne doit pas arriver.

=== exercice | Calcule trois couvertures
- Un seul test est joué sur la note de frais
- Il fait : soumettre, puis approuver
- 1. Couverture de tous les états ?
- 2. Couverture des transitions valides ?
- 3. Couverture de toutes les transitions ?
@@ À toi. Nous gardons la note de frais. L'équipe a joué un seul test : soumettre, puis approuver.
@@ Calcule la couverture des états, puis celle des transitions valides, puis celle de toutes les transitions. Rappel : quatre états, quatre transitions valides, seize cases.
@@ Mets la vidéo en pause et pose les trois divisions.

=== tableau | Correction de l'exercice
| Critère | Calcul | Couverture |
|---|---|---|
| Tous les états | 3 / 4 | 75 % |
| Transitions valides | 2 / 4 | 50 % |
| Toutes les transitions | 2 / 16 | 12,5 % |
@@[1] Le test visite brouillon, soumise et approuvée. Trois états sur quatre, soixante-quinze pour cent. N'oublie pas l'état de départ, il compte.
@@[2,3] Il emprunte deux flèches sur quatre. Cinquante pour cent. Sur l'ensemble des seize cases, il n'en exerce que deux. Douze virgule cinq pour cent. Le même test paraît donc bon ou faible selon le critère. Quand quelqu'un t'annonce une couverture, demande toujours : la couverture de quoi ?

=== points | À retenir
- Combinaison de conditions : table de décision
- Résultat qui dépend de l'histoire : transitions d'état
- On divise par les colonnes réalisables
- Toutes les transitions : valides et interdites
@@ Résumons. Si des conditions se combinent, construis une table. Avec trois conditions, tu pars de huit règles, puis tu réduis et tu vérifies le compte.
@@ Si le résultat dépend de ce qui s'est passé avant, dessine les états.
@@ La couverture d'une table ne compte que les colonnes possibles. Cherche donc les combinaisons impossibles avant de faire ta division.
@@ Et pour les états, distingue bien les trois critères. Jusqu'ici, nous n'avons jamais eu besoin de lire le code. Dans le prochain module, on ouvre la boîte : couverture des instructions et couverture des branches.
