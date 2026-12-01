# Tâches de l'équipe, semaine par semaine

Depuis la semaine 5, le projet est livré en trois tranches hebdomadaires. Le chef de projet a préparé le code et les documents avec l'aide d'un assistant d'intelligence artificielle, comme le permet le cadre du module. Chaque tranche réserve à chaque membre une section liée à son rôle : il l'intègre, la vérifie par un test dédié, la pousse sur `main` sous son nom et doit savoir l'expliquer en séance. Le chapitre 7 du rapport décrit cette organisation.

Une section non intégrée est encadrée par deux repères (`# >>> S5-ASSIA ...` et `# <<< S5-ASSIA` en Python, `<!-- >>> S5-JIHANE ...` et `<<< S5-JIHANE -->` en Markdown) ; son test est ignoré (`skipped`) avec une raison qui renvoie à la fiche. L'intégration continue (`.github/workflows/tests.yml`) relance toute la suite à chaque push.

| Semaine | Membre | Section | Fichier | Fiche |
|---|---|---|---|---|
| S5 (2 décembre 2026) | Wilfried | le réplicateur rejoué sur 30 graines (`replicateur_multi_graines`) | `src/experiences.py` | [wilfried_s5.md](wilfried_s5.md) |
| S5 (2 décembre 2026) | Assia | l'outil `seuils_actualisation` de l'agent, et son branchement dans `OUTILS` | `src/agent_tj_sma.py` | [assia_s5.md](assia_s5.md) |
| S5 (2 décembre 2026) | Marwane | quatre tests du joueur LLM : partie complète contre TFT, réponses sans `CHOIX :`, prompt, sécurité | `tests/test_joueur_llm.py` | [marwane_s5.md](marwane_s5.md) |
| S5 (2 décembre 2026) | Jihane | la section 7.1 « Rôles et rotation » du rapport | `docs/rapport/07_organisation_planification.md` | [jihane_s5.md](jihane_s5.md) |
| S6 (9 décembre 2026) | Wilfried | la meilleure réponse contre TFT par énumération (`meilleure_reponse_sequence`) | `src/experiences.py` | [wilfried_s6.md](wilfried_s6.md) |
| S6 (9 décembre 2026) | Assia | les sections 4.2 « Les trois outils » et 4.3 « Deux niveaux de validation » du rapport | `docs/rapport/04_agents.md` | [assia_s6.md](assia_s6.md) |
| S6 (9 décembre 2026) | Marwane | deux tests qui recalculent le tableau des parties LLM (section 5.3) depuis `resultats/` | `tests/test_livrables.py` | [marwane_s6.md](marwane_s6.md) |
| S6 (9 décembre 2026) | Jihane | la conclusion du rapport (chapitre 8) | `docs/rapport/08_conclusion.md` | [jihane_s6.md](jihane_s6.md) |
| S7 (16 décembre 2026) | Wilfried | la création de l'archive de remise (`creer_archive`) | `tools/archiver.py` | [wilfried_s7.md](wilfried_s7.md) |
| S7 (16 décembre 2026) | Assia | quatre tests d'installation depuis un clone propre | `tests/test_installation.py` | [assia_s7.md](assia_s7.md) |
| S7 (16 décembre 2026) | Marwane | un test qui retrouve chaque chiffre de la section 5.2 dans les sorties du notebook 03 | `tests/test_livrables.py` | [marwane_s7.md](marwane_s7.md) |
| S7 (16 décembre 2026) | Jihane | la section 7.5 « Bilan du Gantt » du rapport | `docs/rapport/07_organisation_planification.md` | [jihane_s7.md](jihane_s7.md) |

Déroulé de chaque semaine : Wilfried publie la tranche et annonce « merge fait » ; chaque membre fait `git pull`, décommente sa section, lance son test, commite à son nom, puis `git pull --rebase` et `git push`. Échéances : S5 avant la séance du mercredi 2 décembre ; S6 avant le mardi 8 décembre au soir ; S7 avant le mardi 15 décembre au soir.

Points d'avancement : S5 présenté par Marwane ; S6 présenté par Jihane ; S7 présenté par Wilfried. Le rapporteur télécharge les PDF de la semaine, les dépose sur le Drive du professeur avant la séance et les présente en dix minutes.

Règles : un commit à son nom par semaine (`[Prénom] verbe + objet (id)`), jamais sous le nom d'un autre, poussé directement sur `main` après les tests verts, aucune section modifiée hors de la sienne.
