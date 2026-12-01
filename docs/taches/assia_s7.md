# Semaine 7 · Assia (développeuse de l'agent) · séance du mercredi 16 décembre 2026

**Ta section** : `S7-ASSIA`, quatre tests d'installation depuis un clone propre, dans `tests/test_installation.py`.  
**Ton test** : `python -m pytest tests/test_installation.py -v` : avant ta modification `0 test`, après `4 passed`.  
**Ton commit** : `[Assia] Tests d'installation depuis un clone propre (S7-A)`.  
**À pousser** : avant le mardi 15 décembre au soir, directement sur `main`.  
**Point d'avancement de la semaine** : présenté par Wilfried.

## À quoi sert ta section

Avant la remise, il faut être sûr qu'un clone propre fonctionne. Ces tests vérifient que tous les modules s'importent sans Ollama, que chaque bibliothèque utilisée par le code est déclarée dans `requirements.txt`, que les scripts répondent à `--help` et que les notebooks livrés ont été exécutés sans erreur.

## Étapes

1. Après le message « merge fait », mets-toi à jour :
   ```
   git checkout main && git pull
   ```
2. Ouvre `tests/test_installation.py` et cherche `S7-ASSIA`.
3. Sélectionne toutes les lignes **entre** `# >>> S7-ASSIA` et `# <<< S7-ASSIA`, puis décommente-les : dans VS Code, `Ctrl+/` (clavier AZERTY : `Ctrl+:`), ou menu *Edit > Toggle Line Comment*. Vérifie que l'indentation est intacte.
4. Supprime les deux lignes repères `# >>> S7-ASSIA ...` et `# <<< S7-ASSIA`.
5. Lance ton test, puis toute la suite :
   ```
   python -m pytest tests/test_installation.py -v
   python -m pytest
   ```
   Ton test doit passer de `0 test` à `4 passed`, et toute la suite doit rester verte.
6. Commite à ton nom et pousse directement sur `main` :
   ```
   git add tests/test_installation.py
   git commit -m "[Assia] Tests d'installation depuis un clone propre (S7-A)"
   git pull --rebase
   git push
   ```
   Si `git push` est refusé, quelqu'un a poussé avant toi : relance `git pull --rebase` puis `git push`. L'intégration continue relance tous les tests sur GitHub (onglet *Actions*) : vérifie la coche verte.

**Sans rien installer** : sur la page du dépôt, appuie sur la touche `.` (VS Code s'ouvre dans le navigateur). Reste sur `main` ; fais les étapes 2 à 4 ; dans l'onglet *Source Control*, écris le message de commit puis *Commit & Push*. Le résultat des tests s'affiche dans l'onglet *Actions* du dépôt.

## Ta marge de liberté

L'essentiel est fait et testé. Tu peux améliorer **à l'intérieur de ta section** (un nom plus clair, un commentaire, une phrase, un cas de test en plus) à condition que ton test et toute la suite restent verts. Ne modifie pas d'autres fichiers : la tranche suivante les modifie, et tu créerais un conflit.

## Ce que tu dois savoir expliquer en séance

- **Comment trouve-t-on les dépendances ?** En lisant les `import` du code avec le module `ast`, sans exécuter le code, puis en retirant la bibliothèque standard et les modules du projet.
- **Pourquoi tester `--help` ?** C'est la façon la plus sûre de vérifier qu'un script se charge (imports, arguments) sans lancer Ollama.
- **Pourquoi le notebook 00 est-il exclu ?** Il est fait pour Google Colab (GPU) et ne s'exécute pas en local.
