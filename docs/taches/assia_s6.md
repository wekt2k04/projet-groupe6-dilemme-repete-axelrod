# Semaine 6 · Assia (développeuse de l'agent) · séance du mercredi 9 décembre 2026

**Ta section** : `S6-ASSIA`, les sections 4.2 « Les trois outils » et 4.3 « Deux niveaux de validation » du rapport, dans `docs/rapport/04_agents.md`.  
**Ton test** : `python -m pytest tests/test_livrables.py -k agent -rs` : avant ta modification `1 skipped`, après `1 passed`.  
**Ton commit** : `[Assia] Outils et validation dans le chapitre de l'agent (S6-A)`.  
**À pousser** : avant le mardi 8 décembre au soir, directement sur `main`.  
**Point d'avancement de la semaine** : présenté par Jihane.

## À quoi sert ta section

Le chapitre 4 décrit l'agent. Les sections 4.2 et 4.3 donnent les outils, leurs arguments et leurs plafonds, puis les deux niveaux de validation (schéma des types, puis contrôle dans l'outil). Le test relit le chapitre et le compare au code : chaque outil branché est décrit, et les plafonds écrits sont exactement ceux du code.

## Étapes

1. Après le message « merge fait », mets-toi à jour :
   ```
   git checkout main && git pull
   ```
2. Ouvre `docs/rapport/04_agents.md` et cherche `S6-ASSIA`.
3. Repère la ligne `<!-- >>> S6-ASSIA ...` et la ligne `<<< S6-ASSIA -->` : tout ce qui est entre les deux est déjà rédigé mais masqué (commentaire HTML).
4. Supprime ces deux lignes repères, et seulement elles : le texte réapparaît dans le rapport.
5. Lance ton test, puis toute la suite :
   ```
   python -m pytest tests/test_livrables.py -k agent -rs
   python -m pytest
   ```
   Ton test doit passer de `1 skipped` à `1 passed`, et toute la suite doit rester verte.
6. Commite à ton nom et pousse directement sur `main` :
   ```
   git add docs/rapport/04_agents.md
   git commit -m "[Assia] Outils et validation dans le chapitre de l'agent (S6-A)"
   git pull --rebase
   git push
   ```
   Si `git push` est refusé, quelqu'un a poussé avant toi : relance `git pull --rebase` puis `git push`. L'intégration continue relance tous les tests sur GitHub (onglet *Actions*) : vérifie la coche verte.

**Sans rien installer** : sur la page du dépôt, appuie sur la touche `.` (VS Code s'ouvre dans le navigateur). Reste sur `main` ; fais les étapes 2 à 4 ; dans l'onglet *Source Control*, écris le message de commit puis *Commit & Push*. Le résultat des tests s'affiche dans l'onglet *Actions* du dépôt.

## Ta marge de liberté

L'essentiel est fait et testé. Tu peux améliorer **à l'intérieur de ta section** (un nom plus clair, un commentaire, une phrase, un cas de test en plus) à condition que ton test et toute la suite restent verts. Ne modifie pas d'autres fichiers : la tranche suivante les modifie, et tu créerais un conflit.

## Ce que tu dois savoir expliquer en séance

- **Quels sont les plafonds ?** 1 000 manches, 2 000 générations, 20 répétitions, 7 stratégies ; au-delà, la valeur est ramenée au plafond avec un avertissement dans la sortie JSON.
- **Quels sont les deux niveaux de validation ?** Le schéma vérifie les types avant l'exécution (`ValidationError`) ; l'outil vérifie ensuite les valeurs (stratégies connues, bruit dans [0, 1]) et renvoie `{"erreur": message}` au lieu de planter.
- **Combien de manches au plus pour un appel ?** 7 stratégies font 28 paires ; 28 × 20 répétitions × 1 000 manches = 560 000 manches.
- **Pourquoi ce test ?** Un rapport qui décrit d'autres plafonds que le code serait faux sans que personne ne le voie ; le test l'empêche.
