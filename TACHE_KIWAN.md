# Tâche automatique : fabriquer et programmer l'épisode suivant de Kiwan

Réponses en français, courtes. Autorisation donnée par Théo le 22/12/2026 : fabriquer et programmer, sans redemander,
les épisodes 5 à 20 (toute la série) de Kiwan sur son TikTok via Metricool, un par jour à 18 h, à partir du 25 décembre 2026. Rien d'autre.

## 0. État
- Lis `etat_kiwan.json` (branche `kit`) : `dernier_episode`, `date_derniere_publication` (AAAA-MM-JJ).
- N = dernier_episode + 1. Date de publication D = date_derniere_publication + 1 jour, à 18:00 Europe/Paris.
- STOP (ne fabrique rien, envoie juste un message) si N > 20.
- Si D 18:00 est déjà passé (run en retard), prends D = aujourd'hui 18:00 si possible, sinon demain 18:00.
- Avant de programmer, vérifie avec `getScheduledPosts` qu'aucun épisode N de Kiwan n'est déjà programmé (pas de doublon).

## 1. Installation (session neuve)
```bash
sudo apt-get install -y ffmpeg libcairo2 >/dev/null 2>&1 || true
mkdir -p ~/.fonts && cp StudioShorts/outils/Anton-Regular.ttf ~/.fonts/ && fc-cache -f
python3 -m venv ~/cbenv && ~/cbenv/bin/pip install -q torch==2.6.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cpu
~/cbenv/bin/pip install -q chatterbox-tts==0.1.7 faster-whisper cairocffi numpy scipy opencv-python-headless pillow
```
Le modèle Chatterbox se télécharge depuis huggingface au premier lancement. Python pour TOUS les scripts : `~/cbenv/bin/python`.

## 2. Écrire l'épisode N
- Dossier : `StudioShorts/moteurs/kiwan/`. Lis `SERIE_KIWAN.md` (synopsis de l'épisode N) et les épisodes de `script.py`
  pour garder le même ton : narration énergique, phrases courtes, 12 à 18 phrases, 60 à 90 s, accroche forte,
  rappel bref de l'épisode précédent, fin à suspense « Suite dans l'épisode N+1 » (sauf l'épisode 20 : fin de la série).
- Format : PARTS[N] = liste de tuples (texte_parlé, sous-titre, nom_de_scène). Nombres en lettres dans le texte parlé.
- Scènes : réutilise au maximum celles de `fruit.py`. Si tu en crées, même style que les existantes ET ajoute leur nom
  dans le tuple de la définition de SCENES. Ajoute TITLES[N] (titre, sous-titre en MAJUSCULES).
- Contrôle : après build_timing, `~/cbenv/bin/python render.py still N <t> /tmp/s.png` sur 3 moments ; regarde les images.

## 3. Fabriquer
`cd StudioShorts/moteurs/kiwan && ~/cbenv/bin/python fabriquer.py N Titre_court`
- `verif_N.txt` : pour chaque ligne `<<<`, supprime `cbv/N_XX.wav`, relance avec `SEED=900` (puis une autre valeur).
  Homophones acceptés. Résultat : `StudioShorts/a_valider/Kiwan_Episode_NN_Titre.mp4` (50 à 120 s, vérifie avec ffprobe).

## 4. Héberger et programmer
- Commit `script.py`, `fruit.py`, `timing.json` sur la branche `kit` ; copie la vidéo à la racine de la branche `videos`, commit, push.
- URL : `https://raw.githubusercontent.com/theopapin266-cmyk/studio-medias/videos/<fichier>.mp4` (vérifie HTTP 200).
- Metricool : `getBrandSettings` pour le blogId, puis `createScheduledPost` : date D 18:00 (+01:00), providers tiktok,
  autoPublish true, media [URL], publicationDate {dateTime, timezone "Europe/Paris"},
  tiktokData {privacyOption "PUBLIC_TO_EVERYONE", title "Kiwan, épisode N : <titre>", autoAddMusic false, isAigc false},
  text : accroche d'une phrase + « Épisode N/20 – abonne-toi pour la suite ! #kiwan #animation #velo #cyclisme #shorts »
  (pas de retour à la ligne).

## 5. Fin
- Mets à jour `etat_kiwan.json`, commit, push sur `kit`.
- Message final : « Épisode N de Kiwan (« titre ») fabriqué et programmé sur TikTok le JJ/MM à 18 h. »
- En cas d'échec : ne programme rien, explique en 2 lignes ce qui a bloqué.
