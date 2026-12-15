# Orpheus pour Windows · 1.3

La version 1.3 réunit les morceaux, les playlists et vingt exercices progressifs dans une application Windows. Sur le PC déjà équipé, lance Orpheus depuis le Bureau. Le raccourci ouvre une fenêtre dédiée de Microsoft Edge (ou Chrome) et un service Python accessible sur la boucle locale uniquement. Sur ce PC, le moteur CPU est installé dans %LOCALAPPDATA%\Orpheus avec ses trois modèles. Cette version ne demande pas de compte, de GPU ou de service cloud.

## Démarrage depuis GitHub

Télécharge et décompresse le dépôt, puis suis les instructions de la section Sources ci-dessous. Le dépôt ne contient ni bibliothèque personnelle ni installateur Windows. Le premier calcul audio télécharge les modèles.

[Ancien notebook Colab 1.1](https://colab.research.google.com/github/Gab-brt/Orpheus/blob/main/Batterie.ipynb) · [Démo autonome 1.1](https://github.com/Gab-brt/Orpheus/blob/main/Demo.html)

## Jouer

- Clique sur la pochette. Choisis le morceau complet, la batterie seule ou l’accompagnement. Espace lance ou met en pause la lecture. La vitesse va de 25 à 100 %.
- Clique sur Importer pour sélectionner une ou plusieurs sessions HTML Orpheus V1 ou 1.1 ou des fichiers MP3, WAV, FLAC, M4A, AAC ou OGG. Utilise des fichiers de confiance. Durée de 4 secondes à 10 minutes, 300 Mo maximum par fichier audio et 100 Mo par session.
- Garde la fenêtre ouverte jusqu’à la fin des imports. La progression est une estimation par étape. Les fichiers sont traités à la suite. Les sessions dont la piste batterie est identique sont reconnues comme doublons. Une nouvelle analyse du même morceau peut produire une piste différente.
- Crée une playlist avec le bouton + et coche les morceaux. Le bouton sur la carte d'un morceau permet de modifier ses playlists. Supprimer une playlist conserve les morceaux.
- Dans Apprentissage, choisis un exercice. Travaille avec la batterie et le clic, la batterie seule ou le métronome seul. Chaque exercice dure quatre mesures en boucle. Commence lentement, remonte progressivement à 100 %, puis valide quand tu maîtrises trois passages de suite. Clique à nouveau sur un exercice validé pour annuler la validation.
- La validation est manuelle. Le programme ne mesure pas ton jeu. La partition est estimée en 4/4 à la double croche. La distinction des toms et la fermeture du charleston restent approximatives.

## S’entraîner avec la version 1.3

Les quatre boutons en haut du lecteur ouvrent les réglages. Clique une seconde fois sur le même bouton pour refermer le panneau. Orpheus garde les réglages pour chaque morceau ou exercice sur cet ordinateur. Les fichiers déjà importés sont compatibles sans nouvelle analyse.

### Boucles

1. Ouvre **Boucles** puis **Sélection sur la partition**. Clique sur la première mesure, puis sur la dernière mesure à inclure. Clique deux fois sur la même mesure pour l’isoler. Pour travailler par temps, maintiens Maj au premier clic puis clique sur le dernier temps à inclure.
2. Tu peux aussi saisir des numéros de mesure, des secondes ou poser **A** puis **B** pendant la lecture. La sélection est visible sur la portée et la forme d’onde.
3. Choisis 2, 5, 10, 20 passages ou une répétition continue. La pause entre deux tours va de 0 à 10 secondes. Pour entendre un nouveau décompte à chaque tour, active d’abord le décompte dans **Tempo**, puis coche l’option dans **Boucles**.
4. Donne un nom au passage puis clique sur **Enregistrer**. Pour le renommer ou le modifier, sélectionne-le dans la liste et clique sur **Mettre à jour**. Pour conserver plusieurs passages, choisis **Nouveau passage** avant de saisir le nouveau nom.

Le bouton **Boucle** conserve les bornes quand tu désactives la répétition. **↤ A** recommence au début du passage. Sortir du passage avec la barre de navigation arrête la boucle et l’accélération. Un clic simple sur la partition rejoint le temps choisi. Survole la forme d’onde pour lire le temps et la mesure. Espace lance ou met en pause la lecture. Les flèches gauche et droite déplacent la lecture de cinq secondes lorsque le lecteur a le focus hors des champs de réglage.

### Mixage

**Original** restitue le morceau complet. Bouger le volume de l’accompagnement ou de la batterie passe au mixage des deux pistes séparées. **Batterie seule** et **Sans batterie** donnent deux réglages immédiats. La séparation peut laisser des traces d’autres instruments. Chaque élément de la batterie virtuelle provient d’une même piste audio.

Le volume général agit aussi sur le métronome et le décompte. Le décompte est audible même si le clic continu est coupé. Les exercices utilisent la batterie et un clic indépendant.

### Tempo

- Choisis un décompte de 1, 2 ou 4 mesures. Active séparément le clic et les quatre voyants. Règle le son, le volume, les subdivisions et l’accent sur le premier temps.
- Pour commencer à 65 % et atteindre 100 %, indique une hausse de 5 points tous les 3 tours, puis active **Accélérer en boucle** et lance la lecture. Le nombre de tours choisi dans Boucles reste prioritaire. Choisis la répétition continue pour garder le tempo cible aussi longtemps que tu veux.
- Choisir une vitesse manuelle arrête l’accélération. Le ralentissement conserve la hauteur par superposition de courts fragments audio. Des artefacts peuvent s’entendre aux vitesses les plus basses.
- Le clic, les temps de la partition et les limites de mesure utilisent la grille estimée du morceau. Si le début de la mesure tombe avant le début de l’enregistrement, la première mesure est partielle.

### Affichage

Choisis une ou deux lignes de une à quatre mesures, puis règle la taille des notes, la hauteur des portées, la couleur et l’épaisseur du curseur. La ligne suivante reste visible quand elle existe. Le curseur parcourt la ligne en entier avant de changer de ligne. Pour lire seulement la partition, masque la batterie.

Les notes colorées et l’anticipation sont désactivées au départ. Active l’anticipation pour voir apparaître progressivement le contour d’un élément entre 100 et 500 ms avant la frappe. L’élément s’illumine au moment de la frappe. Avec l’anticipation coupée, seule l’illumination de frappe reste visible. Le bouton ⛶ ouvre le lecteur en plein écran. Échap permet d’en sortir.

## Données

Ferme l’application avant une sauvegarde. Dans %LOCALAPPDATA%\Orpheus, copie le dossier ui\music et le fichier progression.json (créé à la première sauvegarde). Conserve ces fichiers privés. Les fichiers originaux ne sont pas modifiés. Le profil de fenêtre et les modèles sont indépendants des données musicales. Utilise une seule fenêtre à la fois.

## Sources

Cette archive est destinée au développement. L’installation locale comprend déjà les dépendances. Pour exécuter les sources séparément, extraire dans un dossier accessible en écriture, utiliser Windows x64, Python 3.12 et Edge ou Chrome. Créer un environnement virtuel et lancer depuis le dossier extrait

    python -m pip install -r requirements.txt
    python orpheus.py

Sur une installation neuve, la première analyse nécessite une connexion pour télécharger les modèles dans models. Les modèles et le runtime Python ne sont pas inclus dans les sources. Le lecteur de bureau se trouve dans ui/player.html. Le fichier player.html à la racine conserve le modèle d’export autonome. Exécuter build.py avec Pillow pour reconstruire l’icône. Les exercices sont inclus dans ui/practice. Pour les reconstruire, exécuter exercises.py depuis un dossier contenant le pack Big Rusty WAV sous le nom kit.zip avec scipy, soundfile, numpy et imageio-ffmpeg.

## Crédits

- Détection et séparation reprises d’Orpheus 1.1 : Hybrid Demucs, Onsets and Frames Drums et ADTOF.
- https://github.com/pytorch/audio/blob/v2.8.0/src/torchaudio/models/_hdemucs.py (licence MIT dans hd.py)
- https://huggingface.co/thebluescreen/oaf-drums-onnx
- https://huggingface.co/thebluescreen/adtof-drums-onnx
- Exercices originaux, sons Big Rusty CC0 https://audizer.com/free-drum-kits/big-rusty/
- Disposition inspirée de la Roland HD-3 pour droitier.

