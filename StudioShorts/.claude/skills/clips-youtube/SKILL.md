---
name: clips-youtube
description: Découper une vidéo source (YouTube, stream, réaction) en parties verticales numérotées avec titre et crédit du créateur.
---
1. La source est dans `sources/` (ou téléchargée avec `yt-dlp` si Théo donne un lien et confirme qu'il a le droit de la réutiliser).
2. Transcris avec faster-whisper (modèle small, tableau numpy) pour couper aux pauses, jamais au milieu d'une phrase.
3. Mise en page :
   - créateur face caméra en jeu → `moteurs/clips/webcam_en_haut.py` (ajuste les crop de la webcam et du jeu après avoir regardé une image) ;
   - vidéo 16:9 classique → `moteurs/clips/titre_et_parties.py` (fond flou, titre, pastille rouge « PARTIE n/N », crédit).
4. Durée demandée par Théo (1 ou 2 min). Saute les intros/génériques s'il le demande.
5. Chaque partie → `a_valider/` + fiche `.json` avec « Partie n » dans la description et le crédit du créateur.
