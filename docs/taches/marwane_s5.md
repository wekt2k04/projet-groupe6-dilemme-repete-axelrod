# Semaine 5 · Marwane (testeur) · séance du mercredi 2 décembre 2026

**Ta section** : `S5-MARWANE`, quatre tests du joueur LLM : partie complète contre TFT, réponses sans `CHOIX :`, prompt, sécurité, dans `tests/test_joueur_llm.py`.  
**Ton test** : `python -m pytest tests/test_joueur_llm.py -v` : avant ta modification `12 passed`, après `16 passed`.  
**Ton commit** : `[Marwane] Tests du joueur LLM : partie contre TFT, hors format, sécurité (S5-M)`.  
**À pousser** : avant la séance du mercredi 2 décembre, directement sur `main`.  
**Point d'avancement de la semaine** : présenté par Marwane.

## À quoi sert ta section

Le joueur LLM remplace une stratégie par un modèle de langage : il reçoit l'historique et doit répondre `CHOIX : COOPERER` ou `CHOIX : TRAHIR`. Ces tests, avec un faux modèle étiqueté « scripté », prouvent la mécanique : une partie complète contre TFT, une réponse sans `CHOIX :` qui reçoit le coup par défaut ET est comptée à part, un prompt qui contient bien l'historique, et aucun texte de modèle exécuté.

## Étapes

0. **Une seule fois** : accepte l'invitation au dépôt (e-mail de GitHub ou https://github.com/notifications), puis fais ton premier commit en créant `docs/membres/marwane.md` d'après le modèle de `docs/membres/README.md` (message `[Marwane] Ajout de ma fiche membre`).

1. Après le message « merge fait », mets-toi à jour :
   ```
   git checkout main && git pull
   ```
2. Ouvre `tests/test_joueur_llm.py` et cherche `S5-MARWANE`.
3. Sélectionne toutes les lignes **entre** `# >>> S5-MARWANE` et `# <<< S5-MARWANE`, puis décommente-les : dans VS Code, `Ctrl+/` (clavier AZERTY : `Ctrl+:`), ou menu *Edit > Toggle Line Comment*. Vérifie que l'indentation est intacte.
4. Supprime les deux lignes repères `# >>> S5-MARWANE ...` et `# <<< S5-MARWANE`.
5. Lance ton test, puis toute la suite :
   ```
   python -m pytest tests/test_joueur_llm.py -v
   python -m pytest
   ```
   Ton test doit passer de `12 passed` à `16 passed`, et toute la suite doit rester verte.
6. Commite à ton nom et pousse directement sur `main` :
   ```
   git add tests/test_joueur_llm.py
   git commit -m "[Marwane] Tests du joueur LLM : partie contre TFT, hors format, sécurité (S5-M)"
   git pull --rebase
   git push
   ```
   Si `git push` est refusé, quelqu'un a poussé avant toi : relance `git pull --rebase` puis `git push`. L'intégration continue relance tous les tests sur GitHub (onglet *Actions*) : vérifie la coche verte.

**Sans rien installer** : sur la page du dépôt, appuie sur la touche `.` (VS Code s'ouvre dans le navigateur). Reste sur `main` ; fais les étapes 2 à 4 ; dans l'onglet *Source Control*, écris le message de commit puis *Commit & Push*. Le résultat des tests s'affiche dans l'onglet *Actions* du dépôt.

## Ta marge de liberté

L'essentiel est fait et testé. Tu peux améliorer **à l'intérieur de ta section** (un nom plus clair, un commentaire, une phrase, un cas de test en plus) à condition que ton test et toute la suite restent verts. Ne modifie pas d'autres fichiers : la tranche suivante les modifie, et tu créerais un conflit.

## Ce que tu dois savoir expliquer en séance

- **Que fait-on d'une réponse sans `CHOIX :` ?** Elle reçoit le coup par défaut (coopérer), mais elle est comptée à part dans `defauts` : on ne la remplace jamais en silence par une valeur théorique. Sur nos 400 coups réels, il y en a eu 0.
- **Pourquoi un faux modèle ?** Pour tester sans Ollama et de façon déterministe. Ses sorties sont étiquetées « scripté » : elles prouvent la mécanique, jamais la qualité d'un vrai modèle.
- **Pourquoi tester qu'aucun texte n'est exécuté ?** Règle 5 du guide : jamais d'eval ni d'exec sur un texte de modèle ; un modèle pourrait renvoyer du code.
- **Que montre la partie contre TFT ?** Un joueur qui trahit toujours gagne 5 puis 1 par manche : TFT ne perd que la première manche.

## Tu présentes le point d'avancement (10 minutes)

Télécharge le mini-livrable `docs/avancement/S5.pdf` (Gantt en annexe) et le rapport à l'état de la semaine, `docs/rapport/rapport_groupe6_projet6.pdf`, par les liens directs https://github.com/wekt2k04/projet-groupe6-dilemme-repete-axelrod/raw/main/docs/avancement/S5.pdf et https://github.com/wekt2k04/projet-groupe6-dilemme-repete-axelrod/raw/main/docs/rapport/rapport_groupe6_projet6.pdf. Dépose-les sur le Drive du professeur **avant la séance** et poste-les dans le groupe. Suis l'ordre du mini-livrable : objet, réalisé, choix, écarts prévu/réalisé, questions au professeur, plan de la semaine suivante, Gantt.
