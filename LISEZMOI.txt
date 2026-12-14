# Orpheus pour Windows · 1.2

La version 1.2 réunit les morceaux, les playlists et vingt exercices progressifs dans une application Windows. Sur le PC déjà équipé, lance Orpheus depuis le Bureau. Le raccourci ouvre une fenêtre dédiée de Microsoft Edge (ou Chrome) et un service Python accessible sur la boucle locale uniquement. Sur ce PC, le moteur CPU est installé dans %LOCALAPPDATA%\Orpheus avec ses trois modèles. Cette version ne demande pas de compte, de GPU ou de service cloud.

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

## Données

Ferme l’application avant une sauvegarde. Dans %LOCALAPPDATA%\Orpheus, copie le dossier ui\music et le fichier progression.json (créé à la première sauvegarde). Conserve ces fichiers privés. Les fichiers originaux ne sont pas modifiés. Le profil de fenêtre et les modèles sont indépendants des données musicales. Utilise une seule fenêtre à la fois.

## Sources

Cette archive est destinée au développement. L’installation locale comprend déjà les dépendances. Pour exécuter les sources séparément, extraire dans un dossier accessible en écriture, utiliser Windows x64, Python 3.12 et Edge ou Chrome. Créer un environnement virtuel et lancer depuis le dossier extrait

    python -m pip install -r requirements.txt
    python orpheus.py

Sur une installation neuve, la première analyse nécessite une connexion pour télécharger les modèles dans models. Les modèles et le runtime Python ne sont pas inclus dans les sources. Pour reconstruire le lecteur et l’icône, exécuter build.py avec Pillow. Les exercices sont inclus dans ui/practice. Pour les reconstruire, exécuter exercises.py depuis un dossier contenant le pack Big Rusty WAV sous le nom kit.zip avec scipy, soundfile, numpy et imageio-ffmpeg.

## Crédits

- Détection et séparation reprises d’Orpheus 1.1 : Hybrid Demucs, Onsets and Frames Drums et ADTOF.
- https://github.com/pytorch/audio/blob/v2.8.0/src/torchaudio/models/_hdemucs.py (licence MIT dans hd.py)
- https://huggingface.co/thebluescreen/oaf-drums-onnx
- https://huggingface.co/thebluescreen/adtof-drums-onnx
- Exercices originaux, sons Big Rusty CC0 https://audizer.com/free-drum-kits/big-rusty/
- Disposition inspirée de la Roland HD-3 pour droitier.

