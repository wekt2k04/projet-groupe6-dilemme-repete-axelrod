# -*- coding: utf-8 -*-
"""Installation reproductible : ce qu'un clone propre doit vérifier avant la remise.

Tout s'importe sans Ollama, chaque dépendance du code est déclarée dans requirements.txt, les scripts répondent
à --help et les notebooks livrés ont été exécutés sans erreur.
"""
import ast
import json
import subprocess
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
PAQUETS = {"langchain_core": "langchain-core", "langchain_ollama": "langchain-ollama"}


# >>> S7-ASSIA : tests d'installation depuis un clone propre (docs/taches/assia_s7.md)
# def test_les_modules_s_importent_sans_ollama():
#     import agent_tj_sma, controles_agent, experiences, jeux, joueur_llm, modele_scripte  # noqa: E401, F401
#     assert len(agent_tj_sma.OUTILS) >= 2 and jeux.STRATEGIES


# def test_chaque_dependance_du_code_est_declaree():
#     declares = {l.split(">=")[0].split("==")[0].strip().lower() for l in
#                 (RACINE / "requirements.txt").read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")}
#     locaux = {p.stem for p in (RACINE / "src").glob("*.py")}
#     externes = set()
#     for fichier in [*(RACINE / "src").glob("*.py"), *(RACINE / "scripts").glob("*.py")]:
#         for noeud in ast.walk(ast.parse(fichier.read_text(encoding="utf-8"))):
#             if isinstance(noeud, ast.Import):
#                 externes |= {a.name.split(".")[0] for a in noeud.names}
#             elif isinstance(noeud, ast.ImportFrom) and noeud.module and noeud.level == 0:
#                 externes.add(noeud.module.split(".")[0])
#     externes -= locaux | set(sys.stdlib_module_names)
#     manquants = {m for m in externes if PAQUETS.get(m, m).lower() not in declares}
#     assert manquants == set()


# def test_les_scripts_repondent_a_help():
#     for script in sorted((RACINE / "scripts").glob("*.py")):
#         r = subprocess.run([sys.executable, str(script), "--help"], cwd=RACINE, capture_output=True, text=True,
#                            encoding="utf-8", timeout=120)
#         assert r.returncode == 0 and "usage" in r.stdout.lower(), script.name


# def test_les_notebooks_livres_sont_executes_sans_erreur():
#     for carnet in sorted((RACINE / "notebooks").glob("0[1-9]_*.ipynb")):    # le 00 (Colab) ne s'exécute pas en local
#         cellules = [c for c in json.loads(carnet.read_text(encoding="utf-8"))["cells"] if c["cell_type"] == "code"]
#         assert cellules and all(c["execution_count"] for c in cellules), carnet.name
#         assert not [o for c in cellules for o in c["outputs"] if o["output_type"] == "error"], carnet.name
# <<< S7-ASSIA
