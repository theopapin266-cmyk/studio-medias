# Studio Shorts : installation sur Windows sans droits administrateur

Tout s'installe dans ton compte utilisateur, sans mot de passe admin. Compte environ 45 minutes la première fois.
Il faut un abonnement Claude Pro ou Max : le plan gratuit ne donne pas accès à Claude Code.

> Si c'est un ordinateur de travail (Strate Forme, EIGSI), vérifie d'abord que le service informatique accepte que tu y installes des logiciels. Sinon, utilise un PC personnel.

## 1. Installer Python 3.11 (sans admin)
1. Télécharge **Windows installer (64-bit)** sur https://www.python.org/downloads/release/python-3119/.
2. En bas de la première fenêtre de l'installateur :
   - **décoche** « Use admin privileges when installing py.exe » ;
   - **coche** « Add python.exe to PATH ».
3. Clique sur **Install Now**. Python s'installe pour toi seul, sans demander de droits.

## 2. Copier le kit
Dézippe `StudioShorts.zip` dans **Documents** pour obtenir `Documents\StudioShorts`.

## 3. Tout installer en un double-clic
Double-clique sur `StudioShorts\INSTALLER.bat`. Le script installe :
- les bibliothèques Python (voix, animation, sous-titres) ;
- ffmpeg en version portable ;
- la police Anton, pour toi seul ;
- Claude Code.

Ça prend 10 à 20 minutes. Si Windows affiche « Windows a protégé votre ordinateur », clique sur **Informations complémentaires** puis **Exécuter quand même**.

## 4. Lancer Claude Code et brancher tes réseaux
Ouvre un **nouveau** PowerShell (menu Démarrer, tape « PowerShell ») et entre :
```powershell
cd $HOME\Documents\StudioShorts
claude mcp add --transport http windsor https://mcp.windsor.ai/
claude
```
1. Connecte-toi à ton compte Claude quand le navigateur s'ouvre.
2. Dans Claude, tape `/mcp` et connecte Windsor. C'est le même compte que tu utilises déjà, où ton TikTok est relié.
3. Dans Windsor, relie aussi YouTube et Instagram.
4. Pour publier sur YouTube, dis à Claude : « aide-moi à installer GitHub CLI sans droits admin et à créer le dépôt studio-medias ».

## 5. Utilisation au quotidien
Dans PowerShell, tape `cd $HOME\Documents\StudioShorts`, puis `claude`. Ensuite :
- `/kiwan-episode` : fabrique l'épisode suivant de Kiwan.
- `/histoire-vraie`, `/video-sport` : nouvelles vidéos de ces séries.
- `/clips-youtube` : découpe une vidéo. Mets d'abord la source dans `sources\`.
- `/matin` : prépare la vidéo du jour et la page du matin.
- `/publier` : te montre les vidéos prêtes et ne publie que celles que tu valides.

Tu peux aussi parler normalement, par exemple : « fais-moi l'épisode 6 de Kiwan ».

## 6. Automatique tous les matins (facultatif)
1. Ouvre le **Planificateur de tâches** et choisis **Créer une tâche de base**. Une tâche à ton nom ne demande pas de droits admin.
2. Déclencheur : tous les jours à 6 h 40.
3. Action : **Démarrer un programme**, puis choisis `StudioShorts\outils\lancer_matin.bat`.

Le PC doit être allumé ou en veille. Si ton PC bloque le Planificateur, tape `/matin` toi-même le matin : ça revient au même.

## Ce qui reste manuel
- **TikTok** : l'API n'accepte que des vidéos hébergées sur des sites validés par TikTok. Claude prépare la vidéo et la description, et tu la postes depuis l'appli en 30 secondes.
- **YouTube** : fais un premier essai avec une vidéo « non répertoriée » pour vérifier qu'elle n'est pas bloquée en privé.
- **Validation** : rien n'est publié et aucun commentaire n'est envoyé sans ton « oui ». La routine automatique du matin ne peut pas publier.
- **Voix** : une phrase prend environ 1 minute sur un PC classique, donc un épisode prend 15 à 30 minutes.
