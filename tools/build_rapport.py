# -*- coding: utf-8 -*-
"""Assemble le rapport (docs/rapport/01 à 08) en un PDF et sa source LaTeX.

Usage depuis la racine du dépôt :
    python tools/build_rapport.py --semaine 5 --date "2 décembre 2026"   # rapport d'étape (chapitres présents)
    python tools/build_rapport.py --final                                 # remise : 8 chapitres, aucun emplacement
Sorties : docs/rapport/rapport_groupe6_projet6.pdf et docs/rapport/rapport_groupe6_projet6.tex
(la source .tex se compile depuis la racine du dépôt, à cause des chemins d'images).

Deux sortes d'emplacements dans les chapitres :
- ⟦auto:git⟧ est remplacé, avec --final seulement (le jour de la remise), par l'état de l'historique Git (commits par membre,
  semaines couvertes, pull requests fusionnées), lu sur la branche courante : rien n'est recopié à la main. Dans un
  rapport d'étape, il devient une phrase sans chiffre, pour qu'un PDF préparé à l'avance ne contienne aucun compte périmé ;
- ⟦à compléter : ...⟧ attend une donnée réelle que seul le groupe connaît (réponse du professeur, présence...).
Outils requis : pandoc et xelatex (MiKTeX ou TeX Live).
"""
import argparse
import datetime as dt
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
DOSSIER = RACINE / "docs" / "rapport"
CHAPITRES = sorted(DOSSIER.glob("0[1-8]_*.md"))
GIT_ETAPE = ("La contribution de chacun se lit dans l'historique du dépôt (`git shortlog -sn`) ; le rapport final en "
             "donne le décompte par membre.")
SORTIE = DOSSIER / "rapport_groupe6_projet6"
FILTRE = RACINE / "tools" / "rapport_filtre.lua"

MEMBRES = ["Jihane", "Assia", "Wilfried", "Marwane"]
DEBUT_S1 = dt.date(2026, 11, 11)
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre",
        "novembre", "décembre"]

ENTETE = r"""---
lang: fr-FR
documentclass: article
papersize: a4
fontsize: 11pt
geometry: "margin=2.3cm"
mainfont: Cambria
sansfont: Calibri
monofont: Consolas
mathfont: Cambria Math
colorlinks: true
linkcolor: "black"
urlcolor: "blue"
toc-title: "Table des matières"
header-includes:
  - \usepackage{fancyhdr}
  - \pagestyle{fancy}
  - \fancyhf{}
  - \fancyhead[L]{\small Groupe 6 · Projet 6 · Dilemme du prisonnier répété}
  - \fancyhead[R]{\small ENSA Safi · 2026-2027}
  - \fancyfoot[C]{\thepage}
  - \usepackage{etoolbox}
  - \AtBeginEnvironment{longtable}{\small}
  - \usepackage{float}
  - \floatplacement{figure}{H}
---
"""

GARDE = r"""```{=latex}
\begin{titlepage}
\centering
\includegraphics[height=2.6cm]{docs/assets/logo_ensa.png}\par\vspace{0.8cm}
{\large École Nationale des Sciences Appliquées de Safi\par}
{\normalsize Cycle ingénieur Informatique Décisionnelle et Intelligence Artificielle (IDIA3)\par}
\vspace{0.4cm}
{\normalsize Module : Théorie des Jeux et Systèmes Multi-Agents\par}
\vspace{2.2cm}
\rule{\linewidth}{0.6pt}\par\vspace{0.4cm}
{\LARGE\bfseries Dilemme du prisonnier répété :\par tournoi d'Axelrod et agents LLM\par}
\vspace{0.3cm}
{\large Projet intégrateur n\textsuperscript{o} 6 · @NATURE@\par}
\vspace{0.2cm}\rule{\linewidth}{0.6pt}\par
\vspace{2cm}
{\large\bfseries Groupe 6\par}\vspace{0.3cm}
{\large MARZAQ Jihane\par SADOUR Assia\par TSETSE Komla Edem Wilfried\par ZERBAOUI Marwane\par}
\vspace{1.5cm}
{\normalsize Encadrant : Pr Abdelilah JRAIFI\par}
\vfill
{\normalsize Année universitaire 2026-2027 · version du @DATE@\par}
{\small Dépôt : \url{https://github.com/wekt2k04/projet-groupe6-dilemme-repete-axelrod}\par}
\end{titlepage}
\tableofcontents
\newpage
```
"""


def date_fr(d):
    return f"{d.day} {MOIS[d.month - 1]} {d.year}"


def git(*args):
    return subprocess.run(["git", *args], cwd=RACINE, capture_output=True, text=True, encoding="utf-8",
                          check=True).stdout


def membre_de(auteur):
    for m in MEMBRES:
        if m.lower() in auteur.lower():
            return m
    return auteur


def etat_git():
    """Phrase factuelle sur l'historique de la branche courante (commits hors fusions, semaines, PR fusionnées)."""
    commits = defaultdict(int)
    semaines = defaultdict(set)
    for ligne in git("log", "--no-merges", "--format=%an|%ad", "--date=short", "HEAD").splitlines():
        auteur, jour = ligne.rsplit("|", 1)
        m = membre_de(auteur)
        commits[m] += 1
        s = (dt.date.fromisoformat(jour) - DEBUT_S1).days // 7 + 1
        semaines[m].add(min(max(s, 1), 7))
    pr = len(re.findall(r"Merge pull request #\d+", git("log", "--merges", "--format=%s", "HEAD")))
    total = sum(commits.values())
    parts = []
    for m in MEMBRES:
        if commits[m]:
            sem = ", ".join(f"S{s}" for s in sorted(semaines[m]))
            parts.append(f"{m} : {commits[m]} ({sem})")
        else:
            parts.append(f"{m} : aucun")
    autres = [a for a in commits if a not in MEMBRES]
    phrase = (f"À la génération de ce rapport ({date_fr(dt.date.today())}), l'historique de la branche remise compte "
              f"{total} commits hors fusions ; par membre, avec les semaines couvertes : {' ; '.join(parts)}. ")
    if autres:
        phrase += f"Auteurs hors du groupe : {', '.join(autres)}. "
    phrase += f"{pr} pull request{'s' if pr > 1 else ''} {'ont' if pr > 1 else 'a'} été fusionnée{'s' if pr > 1 else ''}."
    return phrase


def preparer(texte, final=True):
    texte = texte.replace("⟦auto:git⟧", etat_git() if final else GIT_ETAPE)
    # Emplacements humains : rendus visibles en rouge par le filtre Lua.
    texte = re.sub(r"⟦\s*à compléter\s*:\s*(.*?)⟧", r"[**[À compléter : \1]**]{.acompleter}", texte, flags=re.S)
    # Images en pleine largeur si aucune taille n'est donnée.
    texte = re.sub(r"(!\[[^\]]*\]\([^)]+\))(?!\{)", r"\1{width=95%}", texte)
    return texte


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--final", action="store_true", help="rapport final : 8 chapitres et aucun emplacement à compléter")
    ap.add_argument("--semaine", type=int, default=7, help="semaine du rapport d'étape (7 = rapport final)")
    ap.add_argument("--date", default=None, help="date de la version, par exemple « 2 décembre 2026 » (défaut : aujourd'hui)")
    a = ap.parse_args()
    final = a.final or a.semaine >= 7      # page de garde « Rapport final » et huit chapitres exigés
    if not CHAPITRES or (final and len(CHAPITRES) != 8):
        sys.exit(f"ERREUR : {'8 chapitres attendus' if final else 'aucun chapitre'} dans {DOSSIER} ({len(CHAPITRES)} trouvés)")
    restants = []
    for f in CHAPITRES:
        for n, ligne in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            restants += [f"{f.name}:{n} : {m}" for m in re.findall(r"⟦\s*à compléter\s*:\s*(.*?)⟧", ligne)]
    if restants:
        print(f"{len(restants)} emplacement(s) à compléter (signalés en rouge dans le PDF) :")
        print("\n".join("  - " + r for r in restants))
        if a.final:
            sys.exit("ERREUR : version finale refusée tant qu'il reste des emplacements.")
    corps = "\n\n```{=latex}\n\\newpage\n```\n\n".join(preparer(f.read_text(encoding="utf-8"), a.final) for f in CHAPITRES)
    nature = "Rapport final" if final else f"Rapport d'étape · semaine {a.semaine}"
    source = ENTETE + GARDE.replace("@DATE@", a.date or date_fr(dt.date.today())).replace("@NATURE@", nature) + corps
    temp = DOSSIER / "_assemblage.md"
    temp.write_text(source, encoding="utf-8")
    commun = ["pandoc", str(temp.relative_to(RACINE)), "--from=markdown", "--shift-heading-level-by=-1",
              f"--lua-filter={FILTRE.relative_to(RACINE)}", "--resource-path=.", "--standalone"]
    try:
        subprocess.run(commun + ["-o", str(SORTIE.with_suffix(".tex").relative_to(RACINE))], cwd=RACINE, check=True)
        subprocess.run(commun + ["--pdf-engine=xelatex", "-o", str(SORTIE.with_suffix(".pdf").relative_to(RACINE))],
                       cwd=RACINE, check=True)
    finally:
        temp.unlink(missing_ok=True)
    print(f"{SORTIE.with_suffix('.pdf').relative_to(RACINE)} et .tex générés ({nature.lower()}, {len(CHAPITRES)} chapitres).")


if __name__ == "__main__":
    main()
