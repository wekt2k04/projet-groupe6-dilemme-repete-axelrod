# Semaine 7 · Jihane (cheffe de projet) · séance du mercredi 16 décembre 2026

**Ta section** : `S7-JIHANE`, la section 7.5 « Bilan du Gantt » du rapport, dans `docs/rapport/07_organisation_planification.md`.  
**Ton test** : `python -m pytest tests/test_livrables.py -k bilan -rs` : avant ta modification `1 skipped`, après `1 passed`.  
**Ton commit** : `[Jihane] Bilan du Gantt (S7-J)`.  
**À pousser** : avant le mardi 15 décembre au soir, directement sur `main`.  
**Point d'avancement de la semaine** : présenté par Wilfried.

## À quoi sert ta section

Le dernier point d'avancement fait le bilan du Gantt réalisé contre le prévu. La section 7.5 donne le nombre de tâches terminées, nomme chaque tâche en retard avec sa cause, et dit ce que nous referions. Le test compare ce bilan au classeur `docs/gantt_source.xlsx` : même nombre de tâches terminées, et chaque retard du classeur nommé dans le texte.

## Étapes

1. Après le message « merge fait », mets-toi à jour :
   ```
   git checkout main && git pull
   ```
2. Ouvre `docs/rapport/07_organisation_planification.md` et cherche `S7-JIHANE`.
3. Repère la ligne `<!-- >>> S7-JIHANE ...` et la ligne `<<< S7-JIHANE -->` : tout ce qui est entre les deux est déjà rédigé mais masqué (commentaire HTML).
4. Supprime ces deux lignes repères, et seulement elles : le texte réapparaît dans le rapport.
5. Lance ton test, puis toute la suite :
   ```
   python -m pytest tests/test_livrables.py -k bilan -rs
   python -m pytest
   ```
   Ton test doit passer de `1 skipped` à `1 passed`, et toute la suite doit rester verte.
6. Commite à ton nom et pousse directement sur `main` :
   ```
   git add docs/rapport/07_organisation_planification.md
   git commit -m "[Jihane] Bilan du Gantt (S7-J)"
   git pull --rebase
   git push
   ```
   Si `git push` est refusé, quelqu'un a poussé avant toi : relance `git pull --rebase` puis `git push`. L'intégration continue relance tous les tests sur GitHub (onglet *Actions*) : vérifie la coche verte.

**Sans rien installer** : sur la page du dépôt, appuie sur la touche `.` (VS Code s'ouvre dans le navigateur). Reste sur `main` ; fais les étapes 2 à 4 ; dans l'onglet *Source Control*, écris le message de commit puis *Commit & Push*. Le résultat des tests s'affiche dans l'onglet *Actions* du dépôt.

## Ta marge de liberté

L'essentiel est fait et testé. Tu peux améliorer **à l'intérieur de ta section** (un nom plus clair, un commentaire, une phrase, un cas de test en plus) à condition que ton test et toute la suite restent verts. Ne modifie pas d'autres fichiers : la tranche suivante les modifie, et tu créerais un conflit.

## Ce que tu dois savoir expliquer en séance

- **Quel est le principal écart ?** Les tâches prévues en semaines 3 et 4 ont été intégrées en semaine 5 : calendrier décalé par le jour férié du 18 novembre et arrivée de deux membres dans le dépôt en semaine 5.
- **Y a-t-il un écart favorable ?** Les parties LLM, prévues en semaines 5 et 6, ont été terminées en semaine 5 grâce au GPU gratuit.
- **Que referions-nous ?** Ouvrir le dépôt à tous dès la première séance et intégrer chaque contribution la semaine prévue.
