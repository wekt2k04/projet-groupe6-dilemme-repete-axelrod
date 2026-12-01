# Semaine 5 · Wilfried (quant / Python) · séance du mercredi 2 décembre 2026

**Ta section** : `S5-WILFRIED`, le réplicateur rejoué sur 30 graines (`replicateur_multi_graines`), dans `src/experiences.py`.  
**Ton test** : `python -m pytest tests/test_experiences.py -k replicateur -rs` : avant ta modification `1 skipped`, après `1 passed`.  
**Ton commit** : `[Wilfried] Réplicateur rejoué sur 30 graines (S5-W)`.  
**À pousser** : avant la séance du mercredi 2 décembre, directement sur `main`.  
**Point d'avancement de la semaine** : présenté par Marwane.

## À quoi sert ta section

La dynamique du réplicateur part de parts égales et fait croître les stratégies qui gagnent plus que la moyenne. Avec du bruit, la matrice des scores dépend de la graine : on rejoue donc le réplicateur sur 30 graines et on rapporte, pour chaque stratégie, sa part finale moyenne, son écart-type et la fraction de graines où elle a la plus grande part. C'est ce qui montre, au chapitre 5, qu'à 1 % de bruit le gagnant dépend de la graine (rancunier dans 60 % des graines, Pavlov dans 37 %).

## Étapes

0. **Fait le 1er décembre, en tant que propriétaire du dépôt** : publie la tranche de la semaine, puis préviens le groupe (« merge fait »).
   ```
   git checkout main && git pull && git merge --no-ff prep/s5 && python -m pytest && git push
   ```
   Les sections de la semaine apparaissent alors comme tests ignorés (`skipped`), avec leur raison.

1. Après le message « merge fait », mets-toi à jour :
   ```
   git checkout main && git pull
   ```
2. Ouvre `src/experiences.py` et cherche `S5-WILFRIED`.
3. Sélectionne toutes les lignes **entre** `# >>> S5-WILFRIED` et `# <<< S5-WILFRIED`, puis décommente-les : dans VS Code, `Ctrl+/` (clavier AZERTY : `Ctrl+:`), ou menu *Edit > Toggle Line Comment*. Vérifie que l'indentation est intacte.
4. Supprime les deux lignes repères `# >>> S5-WILFRIED ...` et `# <<< S5-WILFRIED`.
5. Lance ton test, puis toute la suite :
   ```
   python -m pytest tests/test_experiences.py -k replicateur -rs
   python -m pytest
   ```
   Ton test doit passer de `1 skipped` à `1 passed`, et toute la suite doit rester verte.
6. Commite à ton nom et pousse directement sur `main` :
   ```
   git add src/experiences.py
   git commit -m "[Wilfried] Réplicateur rejoué sur 30 graines (S5-W)"
   git pull --rebase
   git push
   ```
   Si `git push` est refusé, quelqu'un a poussé avant toi : relance `git pull --rebase` puis `git push`. L'intégration continue relance tous les tests sur GitHub (onglet *Actions*) : vérifie la coche verte.

**Sans rien installer** : sur la page du dépôt, appuie sur la touche `.` (VS Code s'ouvre dans le navigateur). Reste sur `main` ; fais les étapes 2 à 4 ; dans l'onglet *Source Control*, écris le message de commit puis *Commit & Push*. Le résultat des tests s'affiche dans l'onglet *Actions* du dépôt.

## Ta marge de liberté

L'essentiel est fait et testé. Tu peux améliorer **à l'intérieur de ta section** (un nom plus clair, un commentaire, une phrase, un cas de test en plus) à condition que ton test et toute la suite restent verts. Ne modifie pas d'autres fichiers : la tranche suivante les modifie, et tu créerais un conflit.

## Ce que tu dois savoir expliquer en séance

- **Quelle est la formule du réplicateur ?** x_i(t+1) = x_i(t) · f_i / f̄, avec f = M x le score de chaque stratégie contre la population et f̄ = xᵀf la moyenne ; les parts restent positives et de somme 1, car Σ x_i f_i = f̄.
- **Pourquoi plusieurs graines ?** Avec du bruit, chaque tournoi donne une matrice M un peu différente ; une seule graine donnerait une réponse nette mais trompeuse (à 1 % de bruit, le gagnant change d'une graine à l'autre).
- **Que renvoie la fonction ?** Pour chaque stratégie : la part moyenne finale, l'écart-type entre graines et la fraction de graines où sa part est la plus grande.
- **Que vérifie ton test ?** Que les parts moyennes et les fractions « en tête » somment à 1, et que toujours trahir finit marginal sans bruit.
