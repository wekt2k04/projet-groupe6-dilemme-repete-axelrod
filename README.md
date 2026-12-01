# Dilemme du prisonnier répété : tournoi d'Axelrod et agents LLM

[![tests](https://github.com/wekt2k04/projet-groupe6-dilemme-repete-axelrod/actions/workflows/tests.yml/badge.svg)](https://github.com/wekt2k04/projet-groupe6-dilemme-repete-axelrod/actions/workflows/tests.yml)

Projet intégrateur n° 6 du module Théorie des Jeux et Systèmes Multi-Agents (Pr Abdelilah JRAIFI), cycle ingénieur Informatique Décisionnelle et IA (IDIA3), ENSA Safi, année 2026-2027.

Groupe 6 : MARZAQ Jihane, SADOUR Assia, TSETSE Komla Edem Wilfried, ZERBAOUI Marwane.

## Sujet

On simule un tournoi entre six stratégies du dilemme du prisonnier répété (toujours coopérer, toujours trahir, tit-for-tat, rancunier, Pavlov, aléatoire), on mesure l'effet du bruit et l'évolution d'une population par la dynamique du réplicateur, puis on fait jouer des agents LLM locaux (Ollama) contre tit-for-tat et on compare leur comportement aux stratégies classiques. Le lien avec le cours : à horizon fini connu, l'induction à rebours prédit la trahison à chaque manche.

## Résultats principaux

- Sans bruit, le rancunier gagne le tournoi dans les 30 graines (2,664 points par manche) ; à 5 % de bruit, toujours trahir le devance (2,369 contre 2,359).
- Les seuils d'actualisation du cours sont retrouvés : 1/2 pour le rancunier (aussi par simulation), 2/3 pour tit-for-tat.
- Avec horizon annoncé, llama3.1 coopère à 63 % et qwen2.5 à 68 % contre tit-for-tat, là où l'induction à rebours prédit 0 % ; contre tit-for-tat, la meilleure réponse sur dix manches est de coopérer neuf fois puis de trahir (3,2 points par manche).
- Le rapport complet est dans [`docs/rapport/rapport_groupe6_projet6.pdf`](docs/rapport/rapport_groupe6_projet6.pdf).

## Contenu du dépôt

| Chemin | Rôle |
|---|---|
| `src/jeux.py` | fonctions pures : stratégies, `match`, `tournoi`, `replicateur`, seuils de δ |
| `src/experiences.py` | protocoles multi-graines, statistiques par partie, meilleure réponse contre TFT |
| `src/agent_tj_sma.py` | outils `@tool` (`tournoi_axelrod`, `replicateur`, `seuils_actualisation`) et agent LangChain |
| `src/joueur_llm.py`, `src/controles_agent.py`, `src/modele_scripte.py` | joueur LLM (format `CHOIX :`), contrôle des essais de l'agent, faux modèle « scripté » |
| `tests/` | 88 tests pytest : fonctions pures, agent hors ligne, joueur LLM, expériences, cohérence des livrables, installation, archive |
| `notebooks/` | 00 Colab (GPU gratuit), 01 prototype théorique, 02 outils de l'agent, 03 expériences |
| `scripts/` | parties LLM contre une stratégie classique, essais de l'agent avec Ollama |
| `resultats/` | parties LLM et essais de l'agent (JSONL, modèle et empreinte consignés) |
| `docs/` | rapport, points d'avancement, Gantt (image et source), fiche de lecture, figures, explications, fiches des membres et des tâches |
| `tools/` | génération du Gantt, des points d'avancement et du rapport ; archive de remise |
| `CONVENTIONS.md` | conventions du groupe (auto-jeu, bruit, scores par manche, format LLM, Git) |

L'organisation du travail en équipe (rôles, rotation, sections intégrées par chaque membre) est décrite au chapitre 7 du rapport et dans [`docs/taches/`](docs/taches/README.md).

## Installation

```
python -m venv .venv
.venv\Scripts\activate          # Windows ; sous Linux ou macOS : source .venv/bin/activate
pip install -r requirements.txt
python -m pytest
```

Pour les agents LLM, installer Ollama (https://ollama.com), le laisser écouter uniquement sur 127.0.0.1 (ne jamais le définir à 0.0.0.0), puis :

```
ollama pull llama3.1
ollama pull qwen2.5
```

Calcul sur GPU gratuit (parties LLM et essais de l'agent en quelques minutes) : [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/wekt2k04/projet-groupe6-dilemme-repete-axelrod/blob/main/notebooks/00_colab_ollama.ipynb)

## Lancer

```
python -m pytest                                    # tous les tests
jupyter nbconvert --to notebook --execute --inplace notebooks/01_theorie_prototype.ipynb notebooks/02_outils_agent.ipynb notebooks/03_experiences.ipynb
python scripts/run_llm_games.py --modele llama3.1 --horizon annonce --parties 10 --manches 10 --adversaire TFT
python scripts/essai_agent_ollama.py --modele llama3.1 --essais 3
python tools/build_gantt_realise.py 7                # Gantt réalisé
python tools/build_avancement.py 7                   # point d'avancement PDF de la semaine
python tools/build_rapport.py --final                # rapport PDF et source LaTeX
python tools/archiver.py                             # archive de remise projet6_groupe6_remise.zip
```

## Règles du groupe

Un commit au moins par semaine et par membre, au format `[Prénom] verbe + objet`, jamais sous le nom d'un autre ; chaque membre pousse sa contribution sur `main` une fois les tests verts, et l'intégration continue les relance à chaque push. Un résultat obtenu avec le faux modèle est toujours étiqueté « scripté » ; aucune conclusion n'est tirée d'une seule partie. Aucun `eval` ni `exec` sur un texte de modèle.
