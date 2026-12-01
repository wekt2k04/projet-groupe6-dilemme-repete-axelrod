Assemblage : les huit fichiers se lisent dans l'ordre de leur numéro (01 introduction, 02 théorie, 03 Python, 04 agents, 05 expériences, 06 tests, 07 organisation, 08 conclusion).
Chaque fichier commence par son titre de chapitre numéroté ; les sections internes (5.1, 5.2, etc.) suivent déjà ce numéro.
Les images docs/gantt_previsionnel.png et docs/gantt_realise.png sont appelées au chapitre 7 ; les figures de docs/figures vont au chapitre 5.
Génération : `python tools/build_rapport.py --semaine N --date "..."` produit le rapport d'étape de la semaine N avec les chapitres présents ; `python tools/build_rapport.py --final` produit le rapport final (huit chapitres, aucun emplacement à compléter), avec page de garde, table des matières et figures, en PDF et en source LaTeX.
L'emplacement ⟦auto:git⟧ du chapitre 7 est rempli dans le rapport final à partir de l'historique Git (commits par membre, semaines, pull requests fusionnées) ; dans un rapport d'étape, il devient une phrase sans chiffre.
Une section encore commentée (`<!-- >>> SN-PRÉNOM ... <<< SN-PRÉNOM -->`) n'apparaît pas dans le PDF : elle est intégrée par le membre indiqué, selon sa fiche de docs/taches/.
Relectures : Jihane, cheffe de projet, relit 01, 07 et 08 ; Wilfried, quant, relit 02 et 03 ; Assia, développeuse de l'agent, relit 04 ; Marwane, testeur, relit 05 et 06.
Chaque chiffre du chapitre 5 doit se retrouver dans la sortie du notebook 03 ou dans resultats/ : tests/test_livrables.py le vérifie.
