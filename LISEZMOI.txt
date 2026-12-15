# Orpheus pour Windows · 1.5

La version 1.5 réunit les morceaux, les playlists et vingt exercices progressifs dans une application Windows. Sur le PC déjà équipé, lance Orpheus depuis le Bureau. Le raccourci ouvre une fenêtre dédiée de Microsoft Edge (ou Chrome) et un service Python accessible sur la boucle locale uniquement. Sur ce PC, le moteur CPU est installé dans %LOCALAPPDATA%\Orpheus avec ses quatre modèles. Cette version ne demande pas de compte, de GPU ou de service cloud.

## Démarrage depuis GitHub

Télécharge et décompresse le dépôt, puis suis les instructions de la section Sources ci-dessous. Le dépôt ne contient ni bibliothèque personnelle ni installateur Windows. Le premier calcul audio télécharge les modèles.

[Ancien notebook Colab 1.1](https://colab.research.google.com/github/Gab-brt/Orpheus/blob/main/Batterie.ipynb) · [Démo autonome 1.1](https://github.com/Gab-brt/Orpheus/blob/main/Demo.html)

## Premier essai avec Orpheus 1.5

1. Ouvre un titre et clique sur **Adapter**. Sélectionne l’analyse d’origine ou la variante Fidèle si elle existe. Essaie les niveaux 1 à 5. Les changements sont prévisualisés sans écraser ton travail.
2. Coche **Voir les notes retirées**. Les ovales gris indiquent les frappes masquées. Les notes conservées gardent leur instrument et leur instant d’origine.
3. Clique sur **♪ Guide** pour entendre les notes affichées en plus de la piste actuelle. Dans **Mixage**, choisis **Avec musique** pour écouter l’accompagnement et la batterie guide sans la batterie originale. **Guide seul** coupe les pistes enregistrées. Le métronome reste indépendant. Pour revenir au morceau intégral, désactive le guide et clique sur Original.
4. Si le résultat te convient, clique sur **Enregistrer dans Simplifiée**. Ouvre ensuite **Modifier** pour ajuster les frappes. Pour revenir à la partition précédente sans enregistrer, clique sur **Annuler l’aperçu**. À la réouverture, seule la partition enregistrée est chargée.

## Cinq niveaux

| Niveau | Objectif |
|---|---|
| 1 · Découverte | Garder les appuis et les accents structurants. |
| 2 · Débutant | Rétablir les figures régulières, dont le charleston en croches. |
| 3 · Intermédiaire | Ajouter des contretemps, des variations et des fills. |
| 4 · Avancé | Garder la plupart des nuances et écarter certaines figures rapides ou isolées. |
| 5 · Référence | Reprendre toutes les frappes de la référence choisie. |

Le calcul local donne la priorité aux motifs récurrents et aux appuis rythmiques. Il retire des notes sans en inventer. Deux niveaux peuvent coïncider sur une mesure déjà simple. La qualité de l’adaptation dépend de la transcription et de la grille de temps.

Dans **Personnaliser le rythme**, ajuste les curseurs par famille, la coordination et les fills. Les pourcentages règlent la complexité à conserver. Ils ne représentent pas une fraction exacte de notes. Tu peux conserver les accents, autoriser les triolets, les doubles croches, les ouvertures ou les ghost notes, limiter les toms ou ne traiter que les fills. Un réglage personnalisé arrête la progression automatique.

## Travailler un passage

- Active **Carte de difficulté** et survole la bande du vert au rouge. Un clic sur une mesure la met en boucle. Le bouton de suggestion propose ensuite une vitesse et un niveau. La difficulté sur 10 est une estimation de la référence, sans évaluation de ton jeu.
- Pour une section plus longue, indique les mesures de début et de fin, puis **Adapter ici**. Tu peux aussi définir une boucle dans **Boucles** puis activer **Adapter seulement A–B**. Pour travailler à nouveau le titre entier, enlève la restriction et coupe la boucle.
- **Verrouiller** protège les mesures choisies en préservant les frappes de la référence dans les adaptations. Les verrous sont enregistrés par titre et portent sur les numéros de mesure. Vérifie-les après un changement de tempo. Clique sur la croix d’un intervalle pour le libérer.
- Si une variante Simplifiée existe déjà, **Conserver le reste de Simplifiée** remplace seulement les frappes du passage traité et conserve la grille de cette variante. En mode titre entier, l’enregistrement remplace la variante après confirmation.
- Dans **Progression en boucle**, sélectionne le niveau de départ, le nombre de tours et la cible, puis active **Monter de niveau**. La boucle devient continue. À la cible, le niveau reste stable. Les boutons manuels permettent de reprendre le contrôle. L’accélération de vitesse se règle séparément dans Tempo. Le logiciel compte les tours, sans mesurer la réussite.

## Analyse des nouveaux fichiers audio

- **Standard** conserve le moteur de la V1.4 et reste le choix par défaut.
- **Détaillée** utilise le modèle HTDemucs FT spécialisé pour la batterie, avec des blocs superposés à 50 %. La reconnaissance conserve OAF Drums et ADTOF. Un recalage fin cherche les attaques nettes autour des frappes détectées. Le calcul est plus long et ne garantit pas moins d’erreurs. Les deux modes fonctionnent localement sur le processeur dans cette installation.
- Choisis le mode à côté d’**Importer** avant de sélectionner un fichier audio. Les anciennes sessions HTML réutilisent leur analyse. Les morceaux existants restent tels quels. Pour comparer, importe de nouveau le fichier audio en mode détaillé. Si la piste de batterie obtenue est différente, un nouveau titre apparaît, marqué Analyse détaillée dans le lecteur.
- La banque de sons du guide est incluse. Le modèle supplémentaire est déjà présent sur le PC équipé. Sur une installation depuis les sources, le premier import détaillé télécharge environ 316 Mo supplémentaires. Les fichiers audio personnels ne sont pas envoyés au fournisseur des modèles.


## Corriger une partition avec l’éditeur

### Ta première correction

1. Ouvre un morceau et choisis **Batterie seule** pour repérer une frappe. Ralentis avec le sélecteur de vitesse.
2. Clique sur **Modifier**. La portée et la grille montrent une mesure à la fois. Les flèches autour du numéro permettent de changer de mesure.
3. Choisis **Fidèle**. Clique sur une note ou une case colorée, puis change son instrument dans **Note**. Pour corriger un décalage, utilise **−1 ms** ou **+1 ms**.
4. Clique sur **Voir l’original**, puis reviens à la variante pour comparer les indications. Le bouton **Original** en haut règle uniquement l’écoute audio.
5. Attends la mention **Enregistré** et clique sur **Terminer**. La variante choisie pilote désormais la partition et la batterie animée.

L’éditeur modifie les indications de jeu, le placement des frappes et la grille du métronome. Tu entends toujours l’enregistrement d’origine ou ses pistes séparées. La correction d’une note ne produit aucun nouveau son.

### Note

- Clique sur une case vide pour ajouter une frappe. Sélectionne une frappe puis appuie sur Suppr pour la retirer. Un clic droit la retire directement. Si une case affiche un nombre, clique plusieurs fois pour parcourir les frappes superposées.
- Sur la portée, fais glisser la note horizontalement pour la décaler et verticalement pour changer d’instrument. Un clic dans une zone vide ajoute l’instrument choisi. **Voir la batterie** permet de le choisir sur la Roland virtuelle.
- Avec **Aimantation**, les nouvelles frappes et les déplacements suivent la subdivision choisie. Décoche cette option pour placer librement la frappe. Le champ en millisecondes est une position absolue depuis le début du morceau. **Caler** replace la frappe sur la subdivision la plus proche. La portée reste une représentation arrondie du rythme. Une petite correction peut être visible uniquement dans la valeur temporelle et l’animation.
- **Dupliquer** ajoute une frappe une subdivision plus loin. **Superposer** prépare l’ajout au même instant. Choisis l’autre instrument puis valide avec **Ajouter ici**.
- Choisis la technique selon l’instrument. La cloche et la pédale de charleston ont leurs propres lignes. Les lettres D et G indiquent les mains, PD et PG les pieds. L’intensité module la lumière de la frappe.

### Passage

Les deux numéros de mesure sont inclus. **Mesure actuelle** sélectionne la mesure visible. **Reprendre A–B** reprend les mesures de la boucle, même si les bornes se trouvent en milieu de mesure. **Écouter en boucle** permet de répéter la sélection.

**Copier** prend les mesures sélectionnées. Va à la première mesure de destination et clique sur **Coller**. Le contenu y est remplacé au tempo de destination. **Dupliquer** reproduit le passage dans les mesures suivantes. L’enregistrement garde sa durée.

Le filtre permet de traiter un seul instrument. **Quantifier** déplace réellement les frappes sur la subdivision choisie. **Restaurer** récupère les frappes de l’analyse sur la sélection. Pour rétablir aussi le tempo de tout le titre, utilise **Grille d’origine** dans Calage.

### Calage

- Si l’animation des frappes est en retard, applique un décalage négatif. Si elle est en avance, utilise un nombre positif. Les boutons s’additionnent. Les frappes qui dépasseraient la durée sont limitées aux bords du morceau.
- Si le clic est faux, règle la grille. Sélectionne le morceau entier ou les mesures choisies dans **Passage**, saisis le BPM ou utilise **Tap tempo**, puis **Appliquer**. Les boutons ÷ 2 et × 2 préparent la valeur. Le tempo devient fixe sur la zone et décale les repères suivants, en conservant ensuite leurs intervalles. Les frappes restent aux mêmes instants audio.
- Pour corriger le premier temps, place le curseur à l’instant voulu puis clique sur **Premier temps au curseur**. Les boutons ±1 temps décalent les barres de mesure.
- Pour une dérive progressive, indique le numéro d’une mesure et la seconde à laquelle elle doit commencer, puis clique sur **Ancrer**. Ajoute un second repère plus loin. La grille s’ajuste progressivement. Clique sur la croix d’un repère pour le retirer. Pour préserver une zone qui est déjà juste, place un repère à chaque extrémité de cette zone.

### Variantes et sauvegarde

L’analyse originale est protégée. Les trois variantes **Fidèle**, **Simplifiée** et **Personnelle** commencent chacune comme une copie de l’analyse. Pour simplifier à partir des corrections de Fidèle, utilise **Passage → Copier vers → Simplifiée** puis retire toi-même les frappes difficiles.

La sauvegarde est automatique. Ctrl S relance la sauvegarde. Ctrl Z et Ctrl Y annulent et rétablissent jusqu’à 50 modifications par variante tant que le lecteur est ouvert. Ctrl C et Ctrl V copient et collent les mesures hors des champs de saisie. Échap quitte l’édition.

Pour une sauvegarde externe, ferme Orpheus puis copie le dossier **partitions** avec **ui/music** et **progression.json** dans le répertoire d’installation. Ne publie pas ces données personnelles.


## Jouer

- Clique sur la pochette. Choisis le morceau complet, la batterie seule ou l’accompagnement. Espace lance ou met en pause la lecture. La vitesse va de 25 à 100 %.
- Clique sur Importer pour sélectionner une ou plusieurs sessions HTML Orpheus V1 ou 1.1 ou des fichiers MP3, WAV, FLAC, M4A, AAC ou OGG. Utilise des fichiers de confiance. Durée de 4 secondes à 10 minutes, 300 Mo maximum par fichier audio et 100 Mo par session.
- Garde la fenêtre ouverte jusqu’à la fin des imports. La progression est une estimation par étape. Les fichiers sont traités à la suite. Les sessions dont la piste batterie est identique sont reconnues comme doublons. Une nouvelle analyse du même morceau peut produire une piste différente.
- Crée une playlist avec le bouton + et coche les morceaux. Le bouton sur la carte d'un morceau permet de modifier ses playlists. Supprimer une playlist conserve les morceaux.
- Dans Apprentissage, choisis un exercice. Travaille avec la batterie et le clic, la batterie seule ou le métronome seul. Chaque exercice dure quatre mesures en boucle. Commence lentement, remonte progressivement à 100 %, puis valide quand tu maîtrises trois passages de suite. Clique à nouveau sur un exercice validé pour annuler la validation.
- La validation est manuelle. Le programme ne mesure pas ton jeu. La partition est estimée en 4/4 à la double croche. La distinction des toms et la fermeture du charleston restent approximatives.

## S’entraîner avec le lecteur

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

Ferme l’application avant une sauvegarde. Dans %LOCALAPPDATA%\Orpheus, copie les dossiers partitions et ui\music et le fichier progression.json (créé à la première sauvegarde). Conserve ces fichiers privés. Les fichiers originaux ne sont pas modifiés. Le profil de fenêtre et les modèles sont indépendants des données musicales. Utilise une seule fenêtre à la fois.

## Sources

Cette archive est destinée au développement. L’installation locale comprend déjà les dépendances. Pour exécuter les sources séparément, extraire dans un dossier accessible en écriture, utiliser Windows x64, Python 3.12 et Edge ou Chrome. Créer un environnement virtuel et lancer depuis le dossier extrait

    python -m pip install -r requirements.txt
    python orpheus.py

Sur une installation neuve, la première analyse nécessite une connexion pour télécharger les modèles dans models. Les modèles et le runtime Python ne sont pas inclus dans les sources. Le lecteur de bureau se trouve dans ui/player.html. Le fichier player.html à la racine conserve le modèle d’export autonome. Exécuter build.py avec Pillow pour reconstruire l’icône. Les exercices sont inclus dans ui/practice. Pour les reconstruire, exécuter exercises.py depuis un dossier contenant le pack Big Rusty WAV sous le nom kit.zip avec scipy, soundfile, numpy et imageio-ffmpeg.

## Crédits

- Séparation détaillée [HTDemucs FT Drums, export ONNX de StemSplitio](https://huggingface.co/StemSplitio/htdemucs-ft-onnx) · [Demucs](https://github.com/facebookresearch/demucs).
- Batterie guide sur échantillons Big Rusty CC0, banque locale dans ui/kit.json.


- Détection et séparation reprises d’Orpheus 1.1 : Hybrid Demucs, Onsets and Frames Drums et ADTOF.
- https://github.com/pytorch/audio/blob/v2.8.0/src/torchaudio/models/_hdemucs.py (licence MIT dans hd.py)
- https://huggingface.co/thebluescreen/oaf-drums-onnx
- https://huggingface.co/thebluescreen/adtof-drums-onnx
- Exercices originaux, sons Big Rusty CC0 https://audizer.com/free-drum-kits/big-rusty/
- Disposition inspirée de la Roland HD-3 pour droitier.

