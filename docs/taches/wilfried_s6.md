# Semaine 6 · Wilfried (quant / Python) · séance du mercredi 9 décembre 2026

**Ta section** : `S6-WILFRIED`, la meilleure réponse contre TFT par énumération (`meilleure_reponse_sequence`), dans `src/experiences.py`.  
**Ton test** : `python -m pytest tests/test_experiences.py -k meilleure -rs` : avant ta modification `2 skipped`, après `2 passed`.  
**Ton commit** : `[Wilfried] Meilleure réponse contre TFT par énumération (S6-W)`.  
**À pousser** : avant le mardi 8 décembre au soir, directement sur `main`.  
**Point d'avancement de la semaine** : présenté par Jihane.

## À quoi sert ta section

L'induction à rebours prédit la trahison à chaque manche quand l'horizon est connu, mais elle suppose deux joueurs rationnels. Contre tit-for-tat, qui est conditionnel, on cherche la meilleure suite de coups en énumérant les 2¹⁰ = 1 024 suites possibles sur dix manches : c'est coopérer neuf fois puis trahir à la dernière (3,2 points par manche). C'est la référence qui permet, au chapitre 5, de lire les fins de partie des agents LLM.

## Étapes

0. **Jeudi 3 décembre, en tant que propriétaire du dépôt** : publie la tranche de la semaine, puis préviens le groupe (« merge fait »).
   ```
   git checkout main && git pull && git merge --no-ff prep/s6 && python -m pytest && git push
   ```
   Les sections de la semaine apparaissent alors comme tests ignorés (`skipped`), avec leur raison.

1. Après le message « merge fait », mets-toi à jour :
   ```
   git checkout main && git pull
   ```
2. Ouvre `src/experiences.py` et cherche `S6-WILFRIED`.
3. Sélectionne toutes les lignes **entre** `# >>> S6-WILFRIED` et `# <<< S6-WILFRIED`, puis décommente-les : dans VS Code, `Ctrl+/` (clavier AZERTY : `Ctrl+:`), ou menu *Edit > Toggle Line Comment*. Vérifie que l'indentation est intacte.
4. Supprime les deux lignes repères `# >>> S6-WILFRIED ...` et `# <<< S6-WILFRIED`.
5. Lance ton test, puis toute la suite :
   ```
   python -m pytest tests/test_experiences.py -k meilleure -rs
   python -m pytest
   ```
   Ton test doit passer de `2 skipped` à `2 passed`, et toute la suite doit rester verte.
6. Commite à ton nom et pousse directement sur `main` :
   ```
   git add src/experiences.py
   git commit -m "[Wilfried] Meilleure réponse contre TFT par énumération (S6-W)"
   git pull --rebase
   git push
   ```
   Si `git push` est refusé, quelqu'un a poussé avant toi : relance `git pull --rebase` puis `git push`. L'intégration continue relance tous les tests sur GitHub (onglet *Actions*) : vérifie la coche verte.

**Sans rien installer** : sur la page du dépôt, appuie sur la touche `.` (VS Code s'ouvre dans le navigateur). Reste sur `main` ; fais les étapes 2 à 4 ; dans l'onglet *Source Control*, écris le message de commit puis *Commit & Push*. Le résultat des tests s'affiche dans l'onglet *Actions* du dépôt.

## Ta marge de liberté

L'essentiel est fait et testé. Tu peux améliorer **à l'intérieur de ta section** (un nom plus clair, un commentaire, une phrase, un cas de test en plus) à condition que ton test et toute la suite restent verts. Ne modifie pas d'autres fichiers : la tranche suivante les modifie, et tu créerais un conflit.

## Ce que tu dois savoir expliquer en séance

- **Pourquoi une suite fixée à l'avance suffit-elle ?** TFT est déterministe : on sait exactement ce qu'il jouera après chacun de nos coups, donc s'adapter n'apporte rien de plus qu'une bonne suite choisie d'avance.
- **Pourquoi 3,2 ?** Neuf manches à 3 (coopération mutuelle) puis une à 5 (trahison contre un coopérateur) : (9 × 3 + 5) / 10 = 3,2, contre 3 pour TFT contre TFT et 1,4 pour trahir toujours.
- **Pourquoi un plafond de 16 manches ?** L'énumération coûte 2^n parties : 65 536 suites à 16 manches, au-delà le calcul devient long.
- **Que vérifie ton test ?** La suite optimale contre TFT, le score 3,2, le cas trivial contre toujours coopérer (trahir partout, 5) et le refus d'un horizon hors plafond ou d'une stratégie inconnue.
