---
name: kiwan-episode
description: Écrire et fabriquer le prochain épisode de la série animée 2D Kiwan, le petit kiwi (fruits cyclistes).
---
Histoire : Kiwan, petit kiwi poilu harcelé au Vélo Club de Fruitville (Rico l'ananas, Banano la banane, Pastek la pastèque),
aidé par Papi Figue et Lila la fraise, finit champion du monde en épisode 20. Épisodes 1-4 faits (le câble coupé en ép. 4) ;
l'épisode 5 = l'entraînement de 5 h du matin et la sortie club du samedi.
1. Écris l'épisode dans `moteurs/kiwan/script.py` (liste EPn de tuples (parlé, sous-titre ou None, scène), 12-18 phrases,
   accroche + rappel + suspense final « Suite dans l'épisode N+1 »). Les nombres en lettres dans le texte parlé.
2. Réutilise les scènes de `fruit.py` (SCENES) ; crée les nouvelles scènes dans le même style (personnages, décors) si besoin.
   Ajoute le titre dans TITLES et les mots clés dans HL.
3. Contrôle 3 images : `..\..\.venv\Scripts\python.exe render.py still N <temps> test.png` (après build_timing) et regarde-les.
4. `..\..\.venv\Scripts\python.exe fabriquer.py N Titre_court` (depuis moteurs\kiwan). Si verifier.py marque `<<<`, supprime `cbv/N_XX.wav` et relance avec `SEED=` différent.
5. Écris la fiche `.json` dans `a_valider/` (titre « Kiwan, épisode N : … », description + 5 hashtags max).
