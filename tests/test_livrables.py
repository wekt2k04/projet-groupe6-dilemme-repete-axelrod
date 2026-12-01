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

