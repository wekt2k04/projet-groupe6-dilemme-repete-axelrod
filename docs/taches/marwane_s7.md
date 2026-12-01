# Semaine 7 · Marwane (testeur) · séance du mercredi 16 décembre 2026

**Ta section** : `S7-MARWANE`, un test qui retrouve chaque chiffre de la section 5.2 dans les sorties du notebook 03, dans `tests/test_livrables.py`.  
**Ton test** : `python -m pytest tests/test_livrables.py -k classiques -v` : avant ta modification `0 test sélectionné`, après `1 passed`.  
**Ton commit** : `[Marwane] Chiffres des stratégies classiques vérifiés sur le notebook 03 (S7-M)`.  
**À pousser** : avant le mardi 15 décembre au soir, directement sur `main`.  
**Point d'avancement de la semaine** : présenté par Wilfried.

## À quoi sert ta section

Dernier contrôle du testeur : chaque nombre et chaque pourcentage de la section 5.2 (stratégies classiques sur 30 graines) doit se lire dans une sortie exécutée du notebook 03. Un chiffre recopié à la main ou périmé fait échouer le test.

## Étapes

1. Après le message « merge fait », mets-toi à jour :
   ```
   git checkout main && git pull
   ```
2. Ouvre `tests/test_livrables.py` et cherche `S7-MARWANE`.
3. Sélectionne toutes les lignes **entre** `# >>> S7-MARWANE` et `# <<< S7-MARWANE`, puis décommente-les : dans VS Code, `Ctrl+/` (clavier AZERTY : `Ctrl+:`), ou menu *Edit > Toggle Line Comment*. Vérifie que l'indentation est intacte.
4. Supprime les deux lignes repères `# >>> S7-MARWANE ...` et `# <<< S7-MARWANE`.
5. Lance ton test, puis toute la suite :
   ```
   python -m pytest tests/test_livrables.py -k classiques -v
   python -m pytest
   ```
   Ton test doit passer de `0 test sélectionné` à `1 passed`, et toute la suite doit rester verte.
6. Commite à ton nom et pousse directement sur `main` :
   ```
   git add tests/test_livrables.py
   git commit -m "[Marwane] Chiffres des stratégies classiques vérifiés sur le notebook 03 (S7-M)"
   git pull --rebase
   git push
   ```
   Si `git push` est refusé, quelqu'un a poussé avant toi : relance `git pull --rebase` puis `git push`. L'intégration continue relance tous les tests sur GitHub (onglet *Actions*) : vérifie la coche verte.

**Sans rien installer** : sur la page du dépôt, appuie sur la touche `.` (VS Code s'ouvre dans le navigateur). Reste sur `main` ; fais les étapes 2 à 4 ; dans l'onglet *Source Control*, écris le message de commit puis *Commit & Push*. Le résultat des tests s'affiche dans l'onglet *Actions* du dépôt.

## Ta marge de liberté

L'essentiel est fait et testé. Tu peux améliorer **à l'intérieur de ta section** (un nom plus clair, un commentaire, une phrase, un cas de test en plus) à condition que ton test et toute la suite restent verts. Ne modifie pas d'autres fichiers : la tranche suivante les modifie, et tu créerais un conflit.

## Ce que tu dois savoir expliquer en séance

- **Comment le test lit-il le notebook ?** Le fichier .ipynb est du JSON : on concatène les sorties texte des cellules de code et on y cherche chaque nombre du rapport (virgule remplacée par un point).
- **Et les pourcentages ?** 73 % doit apparaître comme 73% ou 0.73 dans la sortie ; 100 % comme 100% ou 1.00.
- **Pourquoi exclure les légendes de figures ?** « intervalle de confiance à 95 % » est un niveau de confiance, pas un résultat du notebook.
