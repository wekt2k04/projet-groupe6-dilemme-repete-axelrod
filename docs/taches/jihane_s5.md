# Semaine 5 · Jihane (cheffe de projet) · séance du mercredi 2 décembre 2026

**Ta section** : `S5-JIHANE`, la section 7.1 « Rôles et rotation » du rapport, dans `docs/rapport/07_organisation_planification.md`.  
**Ton test** : `python -m pytest tests/test_livrables.py -k rotation -rs` : avant ta modification `1 skipped`, après `1 passed`.  
**Ton commit** : `[Jihane] Rôles et rotation dans le rapport (S5-J)`.  
**Relecture de ta pull request** : Wilfried.  
**Point d'avancement de la semaine** : présenté par Marwane.

## À quoi sert ta section

Le guide impose quatre rôles et une rotation à la fin de la semaine 4, visible sur le Gantt. La section 7.1 donne le tableau des rôles avant et après la rotation, et explique comment le groupe travaille depuis la semaine 5. Le test vérifie que le rapport et le classeur du Gantt (`docs/gantt_source.xlsx`, feuille Rôles) disent exactement la même chose.

## Étapes

0. **Une seule fois** : accepte l'invitation au dépôt (e-mail de GitHub ou https://github.com/notifications), puis fais ton premier commit en créant `docs/membres/jihane.md` d'après le modèle de `docs/membres/README.md` (message `[Jihane] Ajout de ma fiche membre`).

1. Mets-toi à jour et crée ta branche :
   ```
   git checkout main && git pull && git checkout -b jihane-s5
   ```
2. Ouvre `docs/rapport/07_organisation_planification.md` et cherche `S5-JIHANE`.
3. Repère la ligne `<!-- >>> S5-JIHANE ...` et la ligne `<<< S5-JIHANE -->` : tout ce qui est entre les deux est déjà rédigé mais masqué (commentaire HTML).
4. Supprime ces deux lignes repères, et seulement elles : le texte réapparaît dans le rapport.
5. Lance ton test, puis toute la suite :
   ```
   python -m pytest tests/test_livrables.py -k rotation -rs
   python -m pytest
   ```
   Ton test doit passer de `1 skipped` à `1 passed`, et toute la suite doit rester verte.
6. Commite à ton nom, pousse et ouvre la pull request vers `main` :
   ```
   git add docs/rapport/07_organisation_planification.md
   git commit -m "[Jihane] Rôles et rotation dans le rapport (S5-J)"
   git push -u origin jihane-s5
   ```
   Sur GitHub, clique sur *Compare & pull request*, demande la relecture à Wilfried. L'intégration continue relance tous les tests : attends la coche verte avant la fusion.

**Sans rien installer** : sur la page du dépôt, appuie sur la touche `.` (VS Code s'ouvre dans le navigateur). En bas à gauche, clique sur `main` puis *Create new branch* (`jihane-s5`) ; fais les étapes 2 à 4 ; dans l'onglet *Source Control*, écris le message de commit, *Commit & Push*, puis *Create Pull Request*. Le résultat des tests s'affiche dans la pull request (onglet *Checks*).

## Ta marge de liberté

L'essentiel est fait et testé. Tu peux améliorer **à l'intérieur de ta section** (un nom plus clair, un commentaire, une phrase, un cas de test en plus) à condition que ton test et toute la suite restent verts. Ne modifie pas d'autres fichiers : la tranche suivante les modifie, et tu créerais un conflit.

## Ce que tu dois savoir expliquer en séance

- **Pourquoi une rotation ?** Le guide interdit un seul « codeur » : à la fin de la semaine 4, chacun passe à un autre rôle (Jihane devient cheffe de projet, Wilfried quant, Assia développeuse de l'agent, Marwane testeur).
- **Que vérifie ton test ?** Que chaque membre a une ligne dans le tableau, que le rôle avant et après rotation est celui du classeur du Gantt, et que la rotation change bien chaque titulaire.
- **Qu'est-ce que le Gantt réalisé ?** Le Gantt prévu en gris et le réalisé en couleur (vert terminé, orange en cours), régénéré depuis le classeur par `tools/build_gantt_realise.py`.
