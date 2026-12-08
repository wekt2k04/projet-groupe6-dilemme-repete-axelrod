# Semaine 6 · Marwane (testeur) · séance du mercredi 9 décembre 2026

**Ta section** : `S6-MARWANE`, deux tests qui recalculent le tableau des parties LLM (section 5.3) depuis `resultats/`, dans `tests/test_livrables.py`.  
**Ton test** : `python -m pytest tests/test_livrables.py -k "tableau or hors_format" -v` : avant ta modification `0 test sélectionné`, après `2 passed`.  
**Ton commit** : `[Marwane] Chiffres des parties LLM recalculés depuis les résultats (S6-M)`.  
**À pousser** : avant le mardi 8 décembre au soir, directement sur `main`.  
**Point d'avancement de la semaine** : présenté par Jihane.

## À quoi sert ta section

Le testeur contrôle que chaque chiffre du rapport a une source. Ces tests relisent les fichiers de parties de `resultats/` et recalculent chaque cellule du tableau 5.3 : coopération moyenne, trajectoires distinctes, coopération à la première et à la dernière manche, score moyen, réponses hors format ; puis ils recomptent les 400 coups.

## Étapes

1. Après le message « merge fait », mets-toi à jour :
   ```
   git checkout main && git pull
   ```
2. Ouvre `tests/test_livrables.py` et cherche `S6-MARWANE`.
3. Sélectionne toutes les lignes **entre** `# >>> S6-MARWANE` et `# <<< S6-MARWANE`, puis décommente-les : dans VS Code, `Ctrl+/` (clavier AZERTY : `Ctrl+:`), ou menu *Edit > Toggle Line Comment*. Vérifie que l'indentation est intacte.
4. Supprime les deux lignes repères `# >>> S6-MARWANE ...` et `# <<< S6-MARWANE`.
5. Lance ton test, puis toute la suite :
   ```
   python -m pytest tests/test_livrables.py -k "tableau or hors_format" -v
   python -m pytest
   ```
   Ton test doit passer de `0 test sélectionné` à `2 passed`, et toute la suite doit rester verte.
6. Commite à ton nom et pousse directement sur `main` :
   ```
   git add tests/test_livrables.py
   git commit -m "[Marwane] Chiffres des parties LLM recalculés depuis les résultats (S6-M)"
   git pull --rebase
   git push
   ```
   Si `git push` est refusé, quelqu'un a poussé avant toi : relance `git pull --rebase` puis `git push`. L'intégration continue relance tous les tests sur GitHub (onglet *Actions*) : vérifie la coche verte.

**Sans rien installer** : sur la page du dépôt, appuie sur la touche `.` (VS Code s'ouvre dans le navigateur). Reste sur `main` ; fais les étapes 2 à 4 ; dans l'onglet *Source Control*, écris le message de commit puis *Commit & Push*. Le résultat des tests s'affiche dans l'onglet *Actions* du dépôt.

## Ta marge de liberté

L'essentiel est fait et testé. Tu peux améliorer **à l'intérieur de ta section** (un nom plus clair, un commentaire, une phrase, un cas de test en plus) à condition que ton test et toute la suite restent verts. Ne modifie pas d'autres fichiers : la tranche suivante les modifie, et tu créerais un conflit.

## Ce que tu dois savoir expliquer en séance

- **Pourquoi l'unité statistique est-elle la partie ?** Les coups d'une partie dépendent les uns des autres ; l'intervalle de confiance est un bootstrap sur les 10 parties, jamais sur les 100 coups.
- **Que veut dire « 3 trajectoires distinctes sur 10 » ?** À température 0,7 avec une graine par partie, les modèles sont presque déterministes : 10 parties ne donnent que 3 suites de coups différentes, ce qui limite ce que l'on peut conclure.
- **Combien de réponses hors format ?** 0 sur 400 coups : le coup par défaut n'a jamais joué.
- **Que se passerait-il si un fichier de résultats changeait ?** Le test échouerait tant que le rapport n'est pas mis à jour : aucun chiffre ne peut diverger de sa source.
