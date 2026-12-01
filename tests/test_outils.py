# -*- coding: utf-8 -*-
"""Tests des outils de remise : l'archive contient tout ce que le guide exige, et rien de parasite."""
import sys
import zipfile
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "tools"))
import archiver  # noqa: E402

creer_archive = getattr(archiver, "creer_archive", None)


@pytest.mark.skipif(creer_archive is None,
                    reason="section S7-WILFRIED à intégrer : création de l'archive (docs/taches/wilfried_s7.md)")
def test_archive_de_remise_complete_et_propre(tmp_path):
    sortie = tmp_path / "remise.zip"
    fichiers = creer_archive(sortie)
    with zipfile.ZipFile(sortie) as archive:
        noms = archive.namelist()
        assert archive.testzip() is None                                       # aucune entrée corrompue
    assert len(noms) == len(fichiers) > 50
    for exige in archiver.EXIGES:                                               # livrables imposés par le guide
        assert f"projet6_groupe6/{exige}" in noms, exige
    parasites = [n for n in noms if "__pycache__" in n or ".venv" in n or n.endswith((".pyc", ".zip"))]
    assert parasites == []
