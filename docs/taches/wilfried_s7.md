# Semaine 7 · Wilfried (quant / Python) · séance du mercredi 16 décembre 2026

**Ta section** : `S7-WILFRIED`, la création de l'archive de remise (`creer_archive`), dans `tools/archiver.py`.  
**Ton test** : `python -m pytest tests/test_outils.py -rs` : avant ta modification `1 skipped`, après `1 passed`.  
**Ton commit** : `[Wilfried] Création de l'archive de remise (S7-W)`.  
**À pousser** : avant le mardi 15 décembre au soir, directement sur `main`.  
**Point d'avancement de la semaine** : présenté par Wilfried.

## À quoi sert ta section

Le guide demande le rapport et le code zippé. `creer_archive` construit l'archive à partir des seuls fichiers suivis par Git (ni environnement virtuel, ni cache) et refuse de la créer s'il manque un fichier exigé (code, tests, notebooks, Gantt, rapport).

## Étapes

0. **Jeudi 10 décembre, en tant que propriétaire du dépôt** : publie la tranche de la semaine, puis préviens le groupe (« merge fait »).
   ```
   git checkout main && git pull && git merge --no-ff prep/s7 && python -m pytest && git push
   ```
   Les sections de la semaine apparaissent alors comme tests ignorés (`skipped`), avec leur raison.

1. Après le message « merge fait », mets-toi à jour :
   ```
   git checkout main && git pull
   ```
2. Ouvre `tools/archiver.py` et cherche `S7-WILFRIED`.
3. Sélectionne toutes les lignes **entre** `# >>> S7-WILFRIED` et `# <<< S7-WILFRIED`, puis décommente-les : dans VS Code, `Ctrl+/` (clavier AZERTY : `Ctrl+:`), ou menu *Edit > Toggle Line Comment*. Vérifie que l'indentation est intacte.
4. Supprime les deux lignes repères `# >>> S7-WILFRIED ...` et `# <<< S7-WILFRIED`.
5. Lance ton test, puis toute la suite :
   ```
   python -m pytest tests/test_outils.py -rs
   python -m pytest
   ```
   Ton test doit passer de `1 skipped` à `1 passed`, et toute la suite doit rester verte.
6. Commite à ton nom et pousse directement sur `main` :
   ```
   git add tools/archiver.py
   git commit -m "[Wilfried] Création de l'archive de remise (S7-W)"
   git pull --rebase
   git push
   ```
   Si `git push` est refusé, quelqu'un a poussé avant toi : relance `git pull --rebase` puis `git push`. L'intégration continue relance tous les tests sur GitHub (onglet *Actions*) : vérifie la coche verte.

**Sans rien installer** : sur la page du dépôt, appuie sur la touche `.` (VS Code s'ouvre dans le navigateur). Reste sur `main` ; fais les étapes 2 à 4 ; dans l'onglet *Source Control*, écris le message de commit puis *Commit & Push*. Le résultat des tests s'affiche dans l'onglet *Actions* du dépôt.

## Ta marge de liberté

L'essentiel est fait et testé. Tu peux améliorer **à l'intérieur de ta section** (un nom plus clair, un commentaire, une phrase, un cas de test en plus) à condition que ton test et toute la suite restent verts. Ne modifie pas d'autres fichiers : la tranche suivante les modifie, et tu créerais un conflit.

## Ce que tu dois savoir expliquer en séance

- **Pourquoi seulement les fichiers suivis par Git ?** C'est la liste exacte de ce qui a été relu et commité : on n'embarque ni `.venv`, ni cache, ni fichier personnel.
- **Que se passe-t-il s'il manque un fichier exigé ?** `FileNotFoundError` : aucune archive incomplète n'est créée.
- **Que vérifie ton test ?** Il crée l'archive dans un dossier temporaire, vérifie qu'elle n'est pas corrompue, qu'elle contient chaque fichier exigé et aucun cache.

## Tu présentes le point d'avancement (10 minutes)

Télécharge le mini-livrable `docs/avancement/S7.pdf` (Gantt en annexe) et le rapport à l'état de la semaine, `docs/rapport/rapport_groupe6_projet6.pdf`, par les liens directs https://github.com/wekt2k04/projet-groupe6-dilemme-repete-axelrod/raw/main/docs/avancement/S7.pdf et https://github.com/wekt2k04/projet-groupe6-dilemme-repete-axelrod/raw/main/docs/rapport/rapport_groupe6_projet6.pdf. Dépose-les sur le Drive du professeur **avant la séance** et poste-les dans le groupe. Suis l'ordre du mini-livrable : objet, réalisé, choix, écarts prévu/réalisé, questions au professeur, plan de la semaine suivante, Gantt.
