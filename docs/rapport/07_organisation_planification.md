## 7. Organisation et planification

### 7.1 Rôles et rotation

Le groupe compte quatre membres, et chacun tient un rôle, comme le demande le guide : chef de projet, quant (Python), développeur de l'agent et testeur. À la fin de la semaine 4, les rôles ont tourné d'un cran, de sorte que chacun a travaillé sur une autre partie du projet pendant la seconde période.

| Membre   | Rôle, semaines 1 à 4      | Rôle, semaines 5 à 7    | Présente en |
| -------- | ------------------------- | ----------------------- | ----------- |
| Wilfried | Chef de projet et théorie | Quant / Python          | S1, S7      |
| Assia    | Quant / Python            | Développeuse de l'agent | S2          |
| Marwane  | Développeur de l'agent    | Testeur                 | S5          |
| Jihane   | Testeuse                  | Cheffe de projet        | S6          |

Le chef de projet a construit le socle du dépôt (structure, conventions, fiche de lecture, Gantt) et préparé le code et les documents du projet avec l'aide d'un assistant d'intelligence artificielle, comme le permet le cadre du module. Assia a intégré le module `jeux.py` final et le notebook 01 en semaine 2. À partir de la semaine 5, le projet a été livré en trois tranches hebdomadaires. Chaque tranche réserve à chaque membre une section liée à son rôle (un outil de l'agent, une fonction d'expérience, une série de tests ou une partie du rapport) : il l'intègre, la vérifie par un test dédié qui passe d'« ignoré » à « réussi », la pousse sur le dépôt sous son nom et doit savoir l'expliquer en séance. Les fiches de `docs/taches/` décrivent ces sections semaine par semaine. La présentation des points d'avancement tourne : chaque membre présente à son tour, puis le tour revient à Wilfried en semaine 7.

### 7.2 Gantt prévu contre Gantt réalisé

Le Gantt prévisionnel (`docs/gantt_previsionnel.png`) a été établi à la première séance. Il découpe le projet en 19 tâches réparties en cinq phases (cadrage, Python, agents, expériences, rapport), chacune avec un responsable et une durée en semaines, et quatre jalons : la fiche de lecture en S1, la rotation des rôles en S4, le rapport à 80 % en S6 et la remise en S7.

![Gantt prévisionnel établi en semaine 1](docs/gantt_previsionnel.png)

La source éditable est le classeur `docs/gantt_source.xlsx`, dont les colonnes de début réel, de fin réelle et de statut sont mises à jour à chaque séance ; l'image du Gantt réalisé est ensuite régénérée par `tools/build_gantt_realise.py`.

![Gantt réalisé, prévu en gris et réalisé en couleur](docs/gantt_realise.png)

La section 7.5 fait le bilan de l'écart entre le prévu et le réalisé.

### 7.3 Discipline Git

Le dépôt GitHub du groupe est organisé selon l'annexe A du guide. Nos règles sont écrites dans `CONVENTIONS.md` : au moins un commit par semaine et par membre, au format `[Prénom] verbe + objet (id étape)`, et jamais de commit sous le nom d'un autre membre. Le propriétaire du dépôt publie chaque tranche sur la branche principale ; chaque membre s'y met à jour, intègre sa section et la pousse directement. Une intégration continue (GitHub Actions, `.github/workflows/tests.yml`) relance toute la suite de tests à chaque push : une contribution qui casse un test se voit aussitôt, et une section pas encore intégrée apparaît comme un test ignoré, avec sa raison. Le prénom dans le message permet de vérifier la contribution de chacun : un nom absent de l'historique ferait passer la note de collective à individuelle. ⟦auto:git⟧

La règle de sécurité du guide sur Ollama est appliquée dans le code et écrite pour le groupe : tous les appels du projet (agent, joueur LLM, scripts) visent `http://127.0.0.1:11434` et jamais une adresse réseau, et la consigne de laisser Ollama écouter uniquement sur `127.0.0.1`, sans jamais le définir à `0.0.0.0`, figure dans les conventions et dans le README. Le réglage d'écoute reste propre à chaque poste : un serveur qui écoute sur toutes les interfaces doit être restreint, ou protégé par le pare-feu, avant tout usage sur un réseau partagé.

### 7.4 Points d'avancement

Chaque semaine, un mini livrable PDF de deux pages au plus est présenté en dix minutes par le membre désigné ; tous sont dans `docs/avancement/`. Il suit toujours la même trame : l'objet, ce qui a été réalisé, les choix, les écarts entre le prévu et le réalisé, les questions au professeur, le plan de la semaine suivante et le Gantt en annexe. Wilfried a présenté la semaine 1 (cadrage, fiche de lecture, Gantt prévisionnel), Assia la semaine 2 (prototype Python), Marwane la semaine 5 (outils de l'agent, joueur LLM et protocole complet des expériences), Jihane la semaine 6 (code finalisé et rapport à 80 %) et de nouveau Wilfried la semaine 7 (remise et bilan). Les questions posées au professeur figurent dans chaque point d'avancement.

<!-- >>> S7-JIHANE : section 7.5, bilan du Gantt (docs/taches/jihane_s7.md)
### 7.5 Bilan du Gantt

À la remise, 19 tâches sur 19 sont terminées. Les tâches dont la fin réelle diffère de la fin prévue sont les suivantes.

- Outils @tool tournoi_axelrod et replicateur ; Tests hors ligne (faux modèle scripté) : prévus en S3, terminés en S5.
- Agent LangChain avec Ollama (verbose=True) ; Chaîne prompt | modèle | parseur, format CHOIX ; Premiers classements selon ε, TFT généreux ; Gantt mis à jour (mi-parcours) : prévus en S4, terminés en S5.
- Réplicateur et écarts à la théorie : prévu en S5, terminé en S6.
- Rédaction du rapport (80 % en S6) : prévue de S5 à S6, terminée en S7.
- Parties LLM : 10 x 10 manches, 2 modèles : prévues de S5 à S6, terminées dès S5.

Le premier écart est le plus important. Le calendrier des séances s'est décalé avec le jour férié du 18 novembre, et deux membres n'ont rejoint le dépôt qu'au début de la semaine 5 : le contenu prévu en semaines 3 et 4 a donc été intégré dans la première tranche, en semaine 5, ce qui a chargé cette semaine. Le deuxième vient de l'analyse : expliquer l'écart entre les agents LLM et l'induction à rebours a demandé la meilleure réponse contre tit-for-tat, calculée en semaine 6. Le rapport, à 80 % en semaine 6 comme prévu, a été achevé en semaine 7 avec ce bilan. Le seul écart favorable concerne les parties LLM, terminées une semaine plus tôt grâce au GPU gratuit.

Si nous recommencions, nous ouvririons le dépôt à tous les membres dès la première séance et nous intégrerions chaque contribution la semaine où elle est prévue, plutôt que de rattraper deux semaines en une seule.
<<< S7-JIHANE -->
