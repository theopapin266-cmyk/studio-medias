---
name: matin
description: Routine du matin. Cherche les tendances, prépare la vidéo du jour dans a_valider/ et écrit la page du matin. Ne publie rien.
---
1. Lis `matin/` (dernières pages), `publie/` et `idees/planning.md` pour savoir où on en est (prochain épisode de Kiwan, parties restantes, etc.).
2. Stats d'hier : avec Windsor (`get_connectors` puis `get_fields`/`get_data`), récupère vues, likes, commentaires des vidéos publiées
   sur 7 jours (TikTok, YouTube, Instagram). Si Windsor ne répond pas, passe.
3. Tendances : 2-3 recherches web rapides sur les sujets qui marchent en Shorts/TikTok FR (mystères vrais, sport, cyclisme).
4. Fabrique UNE vidéo selon le planning (ordre par défaut : lundi/jeudi Kiwan, mardi/vendredi histoire vraie,
   mercredi/samedi sport, dimanche clip si une source attend dans `sources/`). Utilise le skill correspondant.
5. Écris `matin/AAAA-MM-JJ.md` :
   - « Bonjour Théo ! » + ce qui a marché (top 3 vidéos, chiffres) et ce qui a moins marché.
   - Les vidéos qui t'attendent dans `a_valider/` (titre, durée, description).
   - 3 idées pour la semaine suivante, en tenant compte des chiffres.
   - Les commentaires qui méritent une réponse, avec une réponse proposée.
6. Mets à jour `idees/planning.md`. Ne publie rien, ne réponds à aucun commentaire.
