---
name: histoire-vraie
description: Créer une histoire vraie / mystère réel en 3 parties d'environ 1 min, animation 2D style « phare des îles Flannan ».
---
1. Choisis un fait réel peu connu, vérifie les faits par recherche web (dates, noms). Pas de faits divers récents ni de victimes réelles mises en scène de façon choquante.
2. Écris 3 parties dans `moteurs/histoires/script.py` sur le modèle existant (tutoiement, punchlines, cliffhanger à la fin des parties 1 et 2).
3. Dessine les scènes dans `scenes.py` (style existant : couleurs sombres, zooms, flash blanc aux coupes).
4. Voix : `gen_cb3.py`, puis `build_timing.py`, `audio2_p23.py` (adapter les numéros de parties), `render.py video N`, puis assemblage ffmpeg comme `moteurs/kiwan/fabriquer.py`.
5. Sorties : `a_valider/Nom_Partie_N.mp4` + fiche `.json`.
