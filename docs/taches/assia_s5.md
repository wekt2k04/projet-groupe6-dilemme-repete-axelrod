# Semaine 5 · Assia (développeuse de l'agent) · séance du mercredi 2 décembre 2026

**Ta section** : `S5-ASSIA`, l'outil `seuils_actualisation` de l'agent, et son branchement dans `OUTILS`, dans `src/agent_tj_sma.py`.  
**Ton test** : `python -m pytest tests/test_hors_ligne.py -k "seuils or deux_outils" -rs` : avant ta modification `2 skipped`, après `2 passed`.  
**Ton commit** : `[Assia] Outil seuils_actualisation branché à l'agent (S5-A)`.  
**Relecture de ta pull request** : Marwane.  
**Point d'avancement de la semaine** : présenté par Marwane.

## À quoi sert ta section

L'agent LangChain répond aux questions chiffrées en appelant des outils, jamais de mémoire. Cet outil calcule, pour des gains T, R, P, S, si le jeu est un dilemme et les seuils d'actualisation δ au-delà desquels la coopération est stable : 1/2 pour le rancunier et 2/3 pour tit-for-tat. La dernière ligne de la section l'ajoute à la liste des outils de l'agent.

## Étapes

1. Mets-toi à jour et crée ta branche :
   ```
   git checkout main && git pull && git checkout -b assia-s5
   ```
2. Ouvre `src/agent_tj_sma.py` et cherche `S5-ASSIA`.
3. Sélectionne toutes les lignes **entre** `# >>> S5-ASSIA` et `# <<< S5-ASSIA`, puis décommente-les : dans VS Code, `Ctrl+/` (clavier AZERTY : `Ctrl+:`), ou menu *Edit > Toggle Line Comment*. Vérifie que l'indentation est intacte.
4. Supprime les deux lignes repères `# >>> S5-ASSIA ...` et `# <<< S5-ASSIA`.
5. Lance ton test, puis toute la suite :
   ```
   python -m pytest tests/test_hors_ligne.py -k "seuils or deux_outils" -rs
   python -m pytest
   ```
   Ton test doit passer de `2 skipped` à `2 passed`, et toute la suite doit rester verte.
6. Commite à ton nom, pousse et ouvre la pull request vers `main` :
   ```
   git add src/agent_tj_sma.py
   git commit -m "[Assia] Outil seuils_actualisation branché à l'agent (S5-A)"
   git push -u origin assia-s5
   ```
   Sur GitHub, clique sur *Compare & pull request*, demande la relecture à Marwane. L'intégration continue relance tous les tests : attends la coche verte avant la fusion.

**Sans rien installer** : sur la page du dépôt, appuie sur la touche `.` (VS Code s'ouvre dans le navigateur). En bas à gauche, clique sur `main` puis *Create new branch* (`assia-s5`) ; fais les étapes 2 à 4 ; dans l'onglet *Source Control*, écris le message de commit, *Commit & Push*, puis *Create Pull Request*. Le résultat des tests s'affiche dans la pull request (onglet *Checks*).

## Ta marge de liberté

L'essentiel est fait et testé. Tu peux améliorer **à l'intérieur de ta section** (un nom plus clair, un commentaire, une phrase, un cas de test en plus) à condition que ton test et toute la suite restent verts. Ne modifie pas d'autres fichiers : la tranche suivante les modifie, et tu créerais un conflit.

## Ce que tu dois savoir expliquer en séance

- **D'où vient le seuil 1/2 du rancunier ?** Coopérer rapporte R/(1−δ) ; trahir une fois rapporte T + δP/(1−δ). La coopération tient si R/(1−δ) ≥ T + δP/(1−δ), soit δ ≥ (T−R)/(T−P) = (5−3)/(5−1) = 1/2.
- **Et le 2/3 de TFT ?** Contre TFT, la déviation qui alterne trahir et coopérer rapporte (T + δS)/(1−δ²) ; elle n'est pas rentable si δ ≥ (T−R)/(R−S) = 2/3. Le seuil de TFT est le plus grand des deux.
- **Pourquoi la docstring compte-t-elle autant ?** Le modèle ne lit ni le code ni les tests : il choisit l'outil d'après son nom, sa docstring et le type de ses arguments.
- **Que se passe-t-il avec R = 2 ?** Les gains ne vérifient plus T > R > P > S et 2R > T + S : l'outil répond `dilemme: false` sans calculer de seuil.
