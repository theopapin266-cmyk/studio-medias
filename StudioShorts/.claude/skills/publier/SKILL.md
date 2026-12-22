---
name: publier
description: Publier des vidéos de a_valider/ après validation explicite de Théo, et répondre aux commentaires validés.
---
1. Liste `a_valider/` : pour chaque vidéo, titre, durée, plateformes, description. Demande lesquelles publier.
2. N'agis que sur les vidéos pour lesquelles Théo a dit oui dans ce message.
3. YouTube : `gh release upload medias <fichier> --clobber` (dépôt GitHub public « studio-medias » créé une fois avec Théo),
   récupère l'URL de téléchargement, puis Windsor `youtube_upload_video`. Instagram : Windsor `upload_files`.
   TikTok : donne à Théo la vidéo + la description à coller, il publie depuis l'appli.
4. Déplace dans `publie/`, mets à jour la fiche (statut, date, liens). Résume en 2 lignes.
