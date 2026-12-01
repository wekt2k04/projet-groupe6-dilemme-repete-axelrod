# CLAUDE.md : Groupe 6, Projet 6 « Dilemme du prisonnier répété : tournoi d'Axelrod et agents LLM »

Fichier de pilotage : ce qui est fait, ce qui reste, qui le fait, avec quelles commandes et quelle preuve. Il est mis à jour à chaque jalon (journal, §11).

## 1. Aiguillage selon le lecteur

| Tu es… | Lis dans cet ordre |
|---|---|
| Membre du groupe qui ouvre le dépôt | ta fiche de la semaine dans `docs/taches/` (`<prénom>_sX.md`), puis `docs/explications/COMPRENDRE.md` |
| Une session d'IA (quel que soit le membre qui la lance) | §2 en entier, puis §10 (règles selon l'utilisateur de la session) |

## 2. Reprise d'une session en 6 gestes

0. Identifier l'utilisateur (lui demander son prénom s'il ne l'a pas donné) : identité Git et accord avant de pousser en dépendent (§10).
1. Lire ce fichier, puis `docs/explications/COMPRENDRE.md`, `CONVENTIONS.md` et `docs/taches/README.md`.
2. Installer (`pip install -r requirements.txt`) et lancer `python -m pytest -rs` à la racine. Les sections pas encore intégrées apparaissent comme tests ignorés (`skipped`), avec leur raison ; aucun test ne doit échouer.
3. Lire §7 (état) et §8 (plan) ; reprendre à la première case non cochée.
4. Ne rien faire de visible par d'autres (push, PR, invitation, message) sans l'accord de l'utilisateur.
5. Avant de terminer : mettre à jour §7 et §11.

Vocabulaire : `[x]` fait et prouvé (commande ou fichier cité) ; `[ ]` à faire ; **scripté** : sortie du faux modèle, ne prouve que la mécanique ; **section** : bloc préparé et commenté, encadré par `>>> SN-PRÉNOM` et `<<< SN-PRÉNOM`, que le membre indiqué intègre (fiche dans `docs/taches/`). Sources de vérité par ordre de priorité : tests, `CONVENTIONS.md`, ce fichier, `README.md`, `docs/`.

## 3. Contexte et spécification

**Équipe.** Quatre membres : MARZAQ Jihane (`jihane-marzaq`), SADOUR Assia (`as7ia`), TSETSE Komla Edem Wilfried (`wekt2k04`, propriétaire du dépôt), ZERBAOUI Marwane (`MarwaneZe`). Cycle ingénieur IDIA3, ENSA Safi, 2026-2027. Module : Théorie des Jeux et Systèmes Multi-Agents, Pr Abdelilah JRAIFI. Dépôt : `github.com/wekt2k04/projet-groupe6-dilemme-repete-axelrod` (public).

**Rôles.** S1 à S4 : Wilfried chef de projet et théorie, Assia quant / Python, Marwane développeur de l'agent, Jihane testeuse. Après la rotation de la fin de S4 : Jihane cheffe de projet, Wilfried quant, Assia développeuse de l'agent, Marwane testeur. Wilfried, propriétaire du dépôt, publie chaque tranche.

**Calendrier des tranches (décidé le 30/11/2026).** Trois semaines restantes, numérotées S5, S6, S7 : S5 = séance du mercredi 02/12 (rapporteur Marwane), S6 = 09/12 (Jihane), S7 = 16/12 (Wilfried : le tour revient à lui, décidé le 01/12), remise vers le 22-23/12. Points d'avancement déjà présentés : S1 (Wilfried), S2 (Assia). Pas de soutenance finale : à chaque séance, un membre présente 10 minutes d'avancement appuyé sur le Gantt.

**Spécification du projet 6 (guide, page 16).**

| Rubrique | Contenu imposé |
|---|---|
| Gains | (C,C)=(3,3), (C,D)=(0,5), (D,C)=(5,0), (D,D)=(1,1) ; T=5, R=3, P=1, S=0 ; dilemme : T>R>P>S et 2R>T+S |
| Horizon indéterminé | rancunier : coopération stable si δ ≥ (T−R)/(T−P) = 1/2 |
| Réplicateur | x_i(t+1) = x_i(t) f_i / f̄ |
| Lien avec le cours | à horizon fini connu, l'induction à rebours prédit la trahison (mille-pattes) |
| Hypothèses | 200 manches par rencontre ; bruit ε : chaque coup inversé avec la probabilité ε, pour les deux joueurs ; six stratégies : toujours_C, toujours_D, TFT, rancunier, Pavlov, aleatoire |
| Données | tournoi à toutes les paires, auto-jeu compris (convention écrite) ; ε ∈ {0 ; 0,01 ; 0,05} ; graine fixée ; scores moyens par manche |
| Fonctions | `STRATEGIES`, `match(s1, s2, manches, bruit, rng)`, `tournoi(strategies, manches=200, bruit=0.0, seed=0)`, `replicateur(scores, x0, generations)` |
| Tests | TFT/TFT sans bruit = (3,3) ; D contre C = (5,0) ; TFT ne perd que la 1re manche contre D ; parts du réplicateur positives de somme 1 ; seuil δ = 1/2 vérifié par partie à arrêt aléatoire |
| Outils agent | `tournoi_axelrod(strategies, manches, bruit, seed)`, `replicateur(strategies, generations)`, plafonds ; option : spécialiste « jeux répétés » du superviseur du chapitre 6 |
| Expériences | classement selon ε ; TFT résiste-t-il ; TFT généreux ; réplicateur depuis parts égales ; agents LLM : prompt \| modèle \| parseur du TP6, `CHOIX : COOPERER/TRAHIR`, au moins 10 parties de 10 manches par configuration (horizon annoncé ou non × 2 modèles Ollama), fréquence de coopération par manche, comparaison à TFT, comptage à part des réponses sans `CHOIX :` |

Piège connu : le texte extrait du PDF du guide affiche `tournoi(manches=260, bruit=0.8, seed=8)` (erreur d'OCR) ; l'image de la page 16 fait foi : `manches=200, bruit=0.0, seed=0`.

## 4. Cadre imposé par le guide

Règles d'or : (1) tous les membres comprennent tout le code ; (2) le code du cours est le socle, on l'étend (fonctions pures, au moins 2 nouveaux outils `@tool`, nouveaux tests) ; (3) honnêteté expérimentale (faux modèle = « scripté », aucune conclusion sur une seule exécution) ; (4) Git : au moins un commit par semaine et par étudiant, `[Prénom] verbe + objet`, un nom absent de l'historique donne une note individuelle ; (5) sécurité : jamais `eval`/`exec` sur un texte de LLM, outils sans code, paramètres plafonnés, Ollama sur 127.0.0.1 ; (6) Gantt obligatoire (prévisionnel S1, réalisé, rotation en S4, dans le rapport section « Organisation et planification » et dans `docs/` avec sa source).

Phases : 0 fiche de lecture (2 pages, S1) ; 1 théorie ; 2 données et paramètres ; 3 Python ; 4 agents (`.invoke()` sans LLM, puis Ollama avec `verbose=True`) ; 5 expériences.

| Sem. | Attendu pour le point d'avancement |
|---|---|
| S1 | dépôt ; Ollama et llama3.1 ; fiche de lecture ; fonctions du cours à étendre ; Gantt prévisionnel |
| S2 | formules expliquées ; notebook qui retrouve les résultats du cours |
| S3 | outils `@tool` fonctionnels avec `.invoke()` ; premiers tests pytest |
| S4 | agent testé (faux modèle puis Ollama) ; premières expériences ; rotation ; Gantt prévu contre réalisé |
| S5 | protocole complet exécuté ; tableaux ; tests verts |
| S6 | code finalisé ; rapport à 80 % avec Gantt |
| S7 | rapport et code zippé ; bilan du Gantt réalisé |

Barème : mini-comptes rendus 20 %, code et théorie 25 %, agents et expériences 25 %, rapport 15 %, avancement hebdomadaire 15 %.

## 5. Décisions

| Sujet | Décision | Statut |
|---|---|---|
| Auto-jeu | une stratégie joue contre elle-même ; score = moyenne des deux côtés | figé (`CONVENTIONS.md`) |
| Bruit | indépendant pour chaque joueur et chaque coup ; les historiques contiennent les coups exécutés | figé |
| Scores | gains moyens par manche, jamais de totaux | figé |
| Seuil de TFT | 2/3 (déviation alternée T,S,T,S) ; seuil du rancunier 1/2 | figé, vérifié par calcul et par simulation |
| Code du cours | absent des supports et du Drive du professeur (le Drive ne contient que le guide) : agent reconstruit d'après le guide, question posée dans le point d'avancement S5 | figé tant que le professeur ne transmet rien |
| Adversaire d'un agent LLM | tit-for-tat | figé |
| Modèles Ollama | llama3.1 et qwen2.5 | figé |
| Livraison | trois tranches cumulatives `prep/s5` ⊂ `prep/s6` ⊂ `prep/s7` ; une section par membre et par tranche, avec un test ignoré tant qu'elle est commentée ; tout décommenté = état final | figé (30/11/2026) |
| Intégration des sections | Wilfried publie chaque tranche et annonce « merge fait » ; chaque membre fait pull → décommenter → test → commit à son nom → `git pull --rebase` → push, directement sur `main` (pas de branche, de PR ni de relecteur) ; le rapporteur dépose les PDF de la semaine sur le Drive du professeur avant la séance | figé (01/12/2026) |
| Transparence | le chapitre 7 du rapport et `docs/taches/README.md` décrivent le procédé (préparation avec l'aide de l'IA, permise par le module ; intégration par chaque membre) | figé |

## 6. Arborescence et contrats

| Chemin | Contenu |
|---|---|
| `src/` | `jeux.py` (fonctions pures), `experiences.py` (multi-graines, statistiques par partie, meilleure réponse contre TFT), `agent_tj_sma.py` (3 outils `@tool`, agent), `joueur_llm.py`, `controles_agent.py`, `modele_scripte.py` |
| `tests/` | 88 tests : `test_jeux` 25, `test_hors_ligne` 16, `test_joueur_llm` 16, `test_controles_agent` 6, `test_experiences` 13, `test_livrables` 7, `test_installation` 4, `test_outils` 1 |
| `notebooks/` | 00 Colab, 01 théorie, 02 outils, 03 expériences (exécutés) |
| `scripts/`, `resultats/` | parties LLM et essais de l'agent ; leurs résultats JSONL |
| `docs/rapport/` | chapitres 01 à 08 (Markdown), PDF et source LaTeX (`tools/build_rapport.py`) |
| `docs/avancement/` | points d'avancement S1, S2, S5, S6, S7 et leurs sources JSON |
| `docs/taches/` | index et 12 fiches `<prénom>_sX.md` |
| `docs/explications/` | `COMPRENDRE.md` (le projet), `MATIERE.md` (le cours) |
| `docs/` (racine) | fiche de lecture, Gantt prévisionnel, Gantt réalisé et sa source xlsx (annexe A du guide), figures, fiches membres |
| `tools/` | `build_gantt.py`, `build_gantt_realise.py`, `build_avancement.py` (Playwright), `build_rapport.py` (pandoc + xelatex), `archiver.py` |
| `.github/workflows/tests.yml` | intégration continue : `pytest -rs` sur chaque push et chaque PR |

Contrats : `match(s1, s2, manches=200, bruit=0.0, rng=None) -> (score1, score2)` ; `tournoi(strategies=None, manches=200, bruit=0.0, seed=0, repetitions=1) -> (noms, M, classement)` ; `replicateur(M, x0, generations) -> trajectoire` ; `meilleure_reponse_sequence(adversaire, manches) -> (suite, score, nb_suites)` ; `creer_archive(sortie) -> fichiers`.

Régénérer : `python tools/build_gantt_realise.py <semaine>`, `python tools/build_avancement.py <semaine>`, `python tools/build_rapport.py --semaine <N> --date "<date>"` ou `--final`, `python tools/archiver.py`.

## 7. État (30/11/2026)

- [x] `main` = état S2 (PR #30 d'Assia, 18/11). Ancien plan (`prep/s2` à `prep/s7`, `prep/passation`) remplacé ; sauvegardes locales `ancien/prep-*` sur le poste de Wilfried.
- [x] État final vérifié sur `prep/final` (local) : 88 tests verts, notebooks réexécutés sans erreur et identiques, partie LLM rejouée sur CPU identique au GPU, rapport final PDF, archive.
- [x] Tranches `prep/s5`, `prep/s6`, `prep/s7` construites : chaque section commentée laisse la suite verte (tests ignorés) ; la séquence publication → intégration des 4 sections → tranche suivante a été simulée jusqu'au bout, et l'état final obtenu est identique à `prep/final`.
- [ ] S5 (02/12) : sections S5-WILFRIED, S5-ASSIA, S5-MARWANE, S5-JIHANE à intégrer ; Jihane et Marwane acceptent d'abord l'invitation et créent leur fiche membre.
- [ ] S6 (09/12), S7 (16/12) : publier la tranche, puis intégration des sections ; en S7, `python tools/build_rapport.py --final` puis `python tools/archiver.py` sur `main`.
- Ollama du poste de Wilfried : écoute sur `::` (réglage laissé tel quel à sa demande) ; le code n'appelle que `127.0.0.1`.

## 8. Plan

| Quand | Qui | Action | Preuve |
|---|---|---|---|
| avant le 02/12 | Wilfried | fusionner `prep/s5` dans `main` et pousser | CI verte, 4 sections ignorées |
| avant la séance du 02/12 | chacun | sa fiche `docs/taches/<prénom>_s5.md` : décommenter, test, commit, push sur `main` | test qui passe d'ignoré à réussi |
| 02/12 | Marwane | déposer `docs/avancement/S5.pdf` sur le Drive du professeur, le présenter | — |
| jeu. 03/12 | Wilfried | fusionner `prep/s6`, pousser, annoncer « merge fait » | CI verte |
| 03/12 → mar. 08/12 soir | chacun | fiche `_s6.md` | idem |
| 09/12 | Jihane | déposer `docs/avancement/S6.pdf` et le rapport à 80 % sur le Drive, les présenter | — |
| jeu. 10/12 | Wilfried | fusionner `prep/s7`, pousser, annoncer « merge fait » | CI verte |
| 10/12 → mar. 15/12 soir | chacun | fiche `_s7.md` | idem |
| 16/12 | Wilfried | déposer `docs/avancement/S7.pdf` et le rapport sur le Drive, les présenter | — |
| remise | Wilfried | `build_rapport.py --final` (décompte Git réel), `archiver.py` | `projet6_groupe6_remise.zip` |

En cas de conflit sur un fichier binaire lors d'une fusion de tranche (PDF, PNG, xlsx), prendre la version de la tranche (`git checkout --theirs <fichier>`).

## 9. Pièges

Auto-jeu oublié ; bruit appliqué à un seul joueur ; totaux comparés sur des horizons différents ; conclusion tirée d'une seule partie LLM ; OCR du guide (`manches=260`) ; confondre plan complet et chemin joué (induction à rebours) ; comparer des flottants sans tolérance ; réponses LLM sans ligne `CHOIX :` (les compter à part, ne pas les remplacer silencieusement par la valeur théorique) ; Ollama exposé en `0.0.0.0` (le restreindre à `127.0.0.1`) ; `eval` d'une sortie de modèle (interdit) ; un commit fait sous le nom d'un autre membre (interdit).

## 10. Règles selon l'utilisateur de la session

- **Wilfried** (propriétaire) : français, concis, tranché ; il autorise les opérations Git de préparation sur ce dépôt, mais jamais de fusion de PR ni de push sur `main` sans son accord.
- **Un autre membre** : identité Git à son nom (`git config user.name`), messages `[Prénom] verbe + objet (id)` ; il suit sa fiche de `docs/taches/`, intègre sa section, lance son test, commite à son nom et pousse sur `main` (`git pull --rebase` puis `git push`). Jamais de commit sous le nom d'un autre ; ne pas modifier une section qui n'est pas la sienne.
- **Toute session** : aucun `eval`/`exec` sur une sortie de modèle ; résultats du faux modèle étiquetés « scripté » ; aucun chiffre sans sortie exécutée ; ne pas écrire de lignes d'attribution à une IA dans les commits ni les PR ; demander avant toute action visible par d'autres ou irréversible.

## 11. Journal

- 12/11/2026 : socle S1 : structure, conventions, prototype `jeux.py` (8 tests), fiche de lecture, Gantt, point d'avancement S1, `COMPRENDRE.md`, `MATIERE.md`. Dépôt privé créé, trois invitations envoyées. Ollama restreint à 127.0.0.1, llama3.1 et qwen2.5 téléchargés.

- 12/11/2026 : préparation des branches `prep/s2` à `prep/s7` (voir §7). Découvertes : un bug de notre propre contrôle d'essai (`round` sur une chaîne) a masqué trois essais ; llama3.1 écrit des nombres en chaînes (l'outil les convertit) ; les modèles sont quasi déterministes (3 trajectoires distinctes sur 10 parties) ; les parties CPU et GPU de mêmes graines coïncident ; Colab lié à un dépôt privé exigerait un accès à tous les dépôts privés : non accordé, résultats rapatriés sous forme compacte.

- 30/11/2026 : `main` mis à jour (PR #30 d'Assia fusionnée le 18/11). Branche locale `prep/final` : finalisation et vérification complète (voir §7). Le Drive du professeur ne contient que le guide (19 pages) : pas de code du cours. Sur la branche `prep/s7`, les 19 tâches du Gantt sont déjà marquées « Terminé » : c'est une projection, Jihane doit y mettre les semaines réelles.

- 30/11/2026 (soir) : nouveau plan en trois tranches S5, S6, S7 (voir §5, §7, §8). Réorganisation : `docs/explications/`, `docs/taches/`, CI GitHub ; retirés de l'arbre (gardés dans l'historique Git) : `docs/semaines/`, `tools/recuperer.py`, points d'avancement S3 et S4 de l'ancien plan. Trois PDF en double à la racine (guide du professeur, mini-livrables S1 et S2, identiques à `docs/avancement/`) déplacés hors du dépôt dans `Travaux/projet6_hors_depot/`. Ajouts : tests de cohérence des livrables, d'installation et d'archive ; `build_rapport.py --semaine` ; Gantt réel par semaine ; points d'avancement S5 à S7 réécrits (rapporteurs Marwane, Jihane, Assia).

- 01/12/2026 : rapporteur de la semaine 7 : Wilfried (le tour revient à lui après Assia en S2, Marwane en S5 et Jihane en S6). Les membres poussent leur section directement sur `main` (plus de branche, de PR ni de relecteur) : fiches, index des tâches, rapport (§6, §7.1, §7.3, §7.4), `CONVENTIONS.md`, README et points d'avancement S5 et S7 alignés ; le rapporteur dépose les PDF sur le Drive du professeur avant la séance. `prep/s5` (poussée, `main` avancé), `prep/s6` et `prep/s7` reconstruites et revérifiées.

## 12. Guide du membre

**Ce qui compte pour la note** : au moins un commit par semaine à ton nom (`[Prénom] verbe + objet`), comprendre tout le code, savoir expliquer ta section, présenter le point d'avancement quand c'est ton tour, aucune conclusion tirée d'une seule exécution.

**Installer une fois.**
```
git clone https://github.com/wekt2k04/projet-groupe6-dilemme-repete-axelrod.git
cd projet-groupe6-dilemme-repete-axelrod
python -m venv .venv && .venv\Scripts\activate
pip install -r requirements.txt
python -m pytest -rs
```
Sans installation, tout se fait aussi dans le navigateur : touche `.` sur la page du dépôt (github.dev), et l'intégration continue relance les tests à chaque push.

**Chaque semaine** : ouvrir `docs/taches/<prénom>_sX.md` et suivre les étapes (décommenter sa section, lancer son test, commiter à son nom, pousser sur `main`).

**Lire pour comprendre** : `docs/explications/COMPRENDRE.md`, `CONVENTIONS.md`, `docs/fiche_lecture.pdf`, puis `docs/explications/MATIERE.md` selon les besoins.

**Ce qu'on ne fait jamais** : commiter sous le nom d'un autre, pousser sans avoir lancé les tests, modifier la section d'un autre, exposer Ollama sur le réseau, exécuter le texte d'un modèle.
