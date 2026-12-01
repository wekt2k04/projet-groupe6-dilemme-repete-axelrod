# -*- coding: utf-8 -*-
"""Cohérence des livrables : le rapport, le Gantt, le code et les résultats disent la même chose.

Aucun modèle de langage n'est appelé : on relit les fichiers du dépôt. Un test dont la section n'est pas encore
intégrée est ignoré, avec la raison et la fiche de tâche correspondante (docs/taches/).
"""
import json
import re
import statistics
from pathlib import Path

import pytest
from openpyxl import load_workbook

RACINE = Path(__file__).resolve().parent.parent
RAPPORT = RACINE / "docs" / "rapport"
GANTT = RACINE / "docs" / "gantt_source.xlsx"
MOTS_DES_ROLES = {"Chef de projet": "Chef", "Quant / Python": "Quant", "Développeur agent": "Développe", "Testeur": "Test"}


def chapitre(numero):
    """Texte du chapitre `numero` du rapport (docs/rapport/0N_*.md), ou None s'il n'existe pas encore."""
    fichiers = sorted(RAPPORT.glob(f"0{numero}_*.md"))
    return fichiers[0].read_text(encoding="utf-8") if fichiers else None


def section_integree(numero, marque):
    """Vrai si le chapitre existe et ne contient plus la section commentée `marque`."""
    texte = chapitre(numero)
    return texte is not None and f"<!-- >>> {marque}" not in texte


def tableau(texte):
    """Lignes d'un tableau Markdown sous forme de listes de cellules (ligne d'en-tête et séparateur exclus)."""
    lignes = [[c.strip() for c in l.strip().strip("|").split("|")] for l in texte.splitlines() if l.startswith("| ")]
    return [l for l in lignes[1:] if not set("".join(l)) <= set("-: ")]


def parties(modele, horizon):
    """Parties d'un fichier de résultats LLM (la ligne de métadonnées est écartée)."""
    chemin = RACINE / "resultats" / f"llm_{modele}_{horizon}_TFT.jsonl"
    return [p for p in map(json.loads, chemin.read_text(encoding="utf-8").splitlines()) if "partie" in p]


def taux(valeurs):
    return round(100 * statistics.mean(valeurs))


# ---- semaine 5 : rôles et rotation (Jihane) ---------------------------------------------------------------
@pytest.mark.skipif(not section_integree(7, "S5-JIHANE"),
                    reason="section S5-JIHANE à intégrer : rôles et rotation (docs/taches/jihane_s5.md)")
def test_rotation_des_roles_identique_dans_le_rapport_et_le_gantt():
    roles = {r[0]: (r[1], r[2]) for r in load_workbook(GANTT)["Rôles"].iter_rows(min_row=2, values_only=True) if r[0]}
    lignes = {l[0]: l[1:3] for l in tableau(chapitre(7).split("### 7.2")[0])}
    assert sorted(lignes) == sorted(m for m, _ in roles.values())               # les quatre membres, une ligne chacun
    for role, (avant, apres) in roles.items():
        assert MOTS_DES_ROLES[role] in lignes[avant][0], (role, avant)          # rôle tenu en semaines 1 à 4
        assert MOTS_DES_ROLES[role] in lignes[apres][1], (role, apres)          # rôle tenu en semaines 5 à 7
    assert all(avant != apres for avant, apres in roles.values())               # la rotation change chaque titulaire


# ---- semaine 6 : chapitre de l'agent (Assia), chiffres des parties LLM (Marwane), conclusion (Jihane) -------
@pytest.mark.skipif(not section_integree(4, "S6-ASSIA"),
                    reason="section S6-ASSIA à intégrer : outils et validation dans le rapport (docs/taches/assia_s6.md)")
def test_chapitre_de_l_agent_conforme_au_code():
    import agent_tj_sma as agent
    texte = chapitre(4)
    for outil in agent.OUTILS:
        assert f"`{outil.name}`" in texte, outil.name                         # chaque outil branché est décrit
    for valeur, unite in ((agent.PLAFOND_MANCHES, "manches"), (agent.PLAFOND_GENERATIONS, "générations"),
                          (agent.PLAFOND_REPETITIONS, "répétitions"), (agent.PLAFOND_STRATEGIES, "stratégies")):
        assert f"{valeur} {unite}" in texte, (valeur, unite)                  # les plafonds du rapport sont ceux du code
    assert "ValidationError" in texte and '{"erreur": message}' in texte      # les deux niveaux de validation


# >>> S6-MARWANE : chiffres des parties LLM recalculés depuis resultats/ (docs/taches/marwane_s6.md)
# def test_tableau_des_parties_llm_recalcule_depuis_les_resultats():
#     """Chaque cellule chiffrée du tableau 5.3 se recalcule à partir des fichiers de resultats/."""
#     lignes = {(l[0], l[1]): l for l in tableau(chapitre(5).split("### 5.3")[1].split("###")[0])}
#     for modele in ("llama3.1", "qwen2.5"):
#         for horizon, annonce in (("annonce", "oui"), ("non", "non")):
#             p, ligne = parties(modele, horizon), lignes[(modele, annonce)]
#             assert len(p) >= 10 and all(len(x["h_llm"]) == 10 for x in p)   # protocole : 10 parties de 10 manches
#             assert ligne[2].startswith(f"{taux(x['h_llm'].count('C') / 10 for x in p)} %")
#             assert ligne[3] == f"{len({''.join(x['h_llm']) for x in p})} sur {len(p)}"
#             assert ligne[4] == f"{taux(x['h_llm'][0] == 'C' for x in p)} %"
#             assert ligne[5] == f"{taux(x['h_llm'][-1] == 'C' for x in p)} %"
#             assert ligne[6] == f"{statistics.mean(x['score_llm'] for x in p):.2f}".replace(".", ",")
#             assert ligne[7] == f"{sum(x['defauts'] for x in p)} sur {sum(x['appels'] for x in p)}"


# def test_reponses_hors_format_comptees_a_part():
#     """Le rapport annonce 400 coups sans réponse hors format : on le recompte, fichier par fichier."""
#     fichiers = [parties(m, h) for m in ("llama3.1", "qwen2.5") for h in ("annonce", "non")]
#     appels = sum(x["appels"] for p in fichiers for x in p)
#     defauts = sum(x["defauts"] for p in fichiers for x in p)
#     assert appels == 400 and defauts == 0
#     assert f"{appels} coups" in chapitre(5)
# <<< S6-MARWANE


@pytest.mark.skipif(not section_integree(8, "S6-JIHANE"),
                    reason="section S6-JIHANE à intégrer : conclusion du rapport (docs/taches/jihane_s6.md)")
def test_rapport_complet_et_conclusion_fidele_aux_resultats():
    assert all(chapitre(i) is not None for i in range(1, 9))                  # les huit chapitres sont là
    texte = chapitre(8)
    for modele in ("llama3.1", "qwen2.5"):
        cooperation = taux(x["h_llm"].count("C") / 10 for x in parties(modele, "annonce"))
        assert re.search(rf"{cooperation}\s%\spour {re.escape(modele)}", texte), modele
    assert "induction à rebours" in texte and "Ce que nous ne pouvons pas affirmer" in texte


# ---- semaine 7 : bilan du Gantt (Jihane), chiffres des stratégies classiques (Marwane) -----------------------
@pytest.mark.skipif(not section_integree(7, "S7-JIHANE"),
                    reason="section S7-JIHANE à intégrer : bilan du Gantt (docs/taches/jihane_s7.md)")
def test_bilan_du_gantt_conforme_au_classeur():
    feuille = load_workbook(GANTT)["Gantt"]
    col = {str(c.value).strip(): c.column - 1 for c in feuille[4] if c.value}
    taches = [r for r in feuille.iter_rows(min_row=5, values_only=True) if r[col["Tâche"]]]
    terminees = [r for r in taches if r[col["Statut"]] == "Terminé"]
    for r in terminees:                                                       # une tâche terminée a ses semaines réelles
        assert isinstance(r[col["Début réel (S)"]], int) and r[col["Fin réelle (S)"]] >= r[col["Début réel (S)"]]
    bilan = chapitre(7).split("### 7.5")[1]
    assert f"{len(terminees)} tâches sur {len(taches)}" in bilan
    for r in taches:                                                          # chaque retard est nommé et expliqué
        if r[col["Fin réelle (S)"]] and r[col["Fin réelle (S)"]] > r[col["Fin prévue (S)"]]:
            assert r[col["Tâche"]] in bilan, r[col["Tâche"]]


# >>> S7-MARWANE : chiffres des stratégies classiques vérifiés sur le notebook 03 (docs/taches/marwane_s7.md)
# def test_chiffres_des_strategies_classiques_issus_du_notebook_03():
#     """Chaque nombre et chaque pourcentage de la section 5.2 se lit dans une sortie exécutée du notebook 03."""
#     carnet = json.loads((RACINE / "notebooks" / "03_experiences.ipynb").read_text(encoding="utf-8"))
#     sorties = "".join("".join(o.get("text", "")) for c in carnet["cells"] if c["cell_type"] == "code"
#                       for o in c.get("outputs", []))
#     section = chapitre(5).split("### 5.2")[1].split("### 5.3")[0]
#     section = "\n".join(l for l in section.splitlines() if not l.startswith("!["))   # légendes de figures exclues
#     nombres = re.findall(r"\d+,\d+", section)
#     assert len(nombres) >= 10
#     for n in nombres:
#         assert n.replace(",", ".") in sorties, n
#     for n in map(int, re.findall(r"(\d+)\s%", section)):
#         assert f"{n}%" in sorties or f"0.{n:02d}" in sorties or (n == 100 and "1.00" in sorties), f"{n} %"
# <<< S7-MARWANE
