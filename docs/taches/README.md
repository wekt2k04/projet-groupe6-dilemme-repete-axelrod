# Tâches de l'équipe, semaine par semaine

Depuis la semaine 5, le projet est livré en trois tranches hebdomadaires. Le chef de projet a préparé le code et les documents avec l'aide d'un assistant d'intelligence artificielle, comme le permet le cadre du module. Chaque tranche réserve à chaque membre une section liée à son rôle : il l'intègre, la vérifie par un test dédié, la pousse sur `main` sous son nom et doit savoir l'expliquer en séance. Le chapitre 7 du rapport décrit cette organisation.

Une section non intégrée est encadrée par deux repères (`# >>> S5-ASSIA ...` et `# <<< S5-ASSIA` en Python, `<!-- >>> S5-JIHANE ...` et `<<< S5-JIHANE -->` en Markdown) ; son test est ignoré (`skipped`) avec une raison qui renvoie à la fiche. L'intégration continue (`.github/workflows/tests.yml`) relance toute la suite à chaque push.

| Semaine | Membre | Section | Fichier | Fiche |
|---|---|---|---|---|
| S5 (2 décembre 2026) | Wilfried | le réplicateur rejoué sur 30 graines (`replicateur_multi_graines`) | `src/experiences.py` | [wilfried_s5.md](wilfried_s5.md) |
| S5 (2 décembre 2026) | Assia | l'outil `seuils_actualisation` de l'agent, et son branchement dans `OUTILS` | `src/agent_tj_sma.py` | [assia_s5.md](assia_s5.md) |
| S5 (2 décembre 2026) | Marwane | quatre tests du joueur LLM : partie complète contre TFT, réponses sans `CHOIX :`, prompt, sécurité | `tests/test_joueur_llm.py` | [marwane_s5.md](marwane_s5.md) |
| S5 (2 décembre 2026) | Jihane | la section 7.1 « Rôles et rotation » du rapport | `docs/rapport/07_organisation_planification.md` | [jihane_s5.md](jihane_s5.md) |

Déroulé de chaque semaine : Wilfried publie la tranche et annonce « merge fait » ; chaque membre fait `git pull`, décommente sa section, lance son test, commite à son nom, puis `git pull --rebase` et `git push`. Échéances : S5 avant la séance du mercredi 2 décembre.

Points d'avancement : S5 présenté par Marwane. Le rapporteur télécharge les PDF de la semaine, les dépose sur le Drive du professeur avant la séance et les présente en dix minutes.

Règles : un commit à son nom par semaine (`[Prénom] verbe + objet (id)`), jamais sous le nom d'un autre, poussé directement sur `main` après les tests verts, aucune section modifiée hors de la sienne.
