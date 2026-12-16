# Orpheus pour Windows · 1.7

Orpheus réunit les morceaux, les playlists et vingt exercices progressifs dans une application Windows. Le raccourci de bureau ouvre une fenêtre Edge ou Chrome et un service Python sur la boucle locale. Le traitement audio est local. La carte NVIDIA est facultative.

## Démarrage depuis GitHub

Télécharge et décompresse le dépôt, puis suis les instructions de la section Sources ci-dessous. Le dépôt ne contient ni bibliothèque personnelle ni installateur Windows. Le premier calcul audio télécharge les modèles.

[Ancien notebook Colab 1.1](https://colab.research.google.com/github/Gab-brt/Orpheus/blob/main/Batterie.ipynb) · [Démo autonome 1.1](https://github.com/Gab-brt/Orpheus/blob/main/Demo.html)

## Visite guidée

Au premier démarrage, choisis **Commencer** ou **Passer**. Retrouve la visite depuis le menu de gauche, avec **Aide** dans le lecteur ou avec **F1**. Le sommaire permet de chercher une commande, par exemple « boucle » ou « calage ».

La visite utilise un morceau de démonstration isolé. Utilise les flèches gauche et droite pour naviguer, **Échap** pour quitter. Tu peux reprendre une visite interrompue depuis le sommaire. Si tu jouais un morceau, il reste en pause à ta position.

## Retrouver un morceau

**Accueil** propose une reprise à la dernière position enregistrée à partir de la première écoute en V1.7. Le lecteur s’ouvre en pause. Le bouton **Retour** enregistre la position. La lecture enregistre aussi un point de reprise toutes les cinq secondes environ. Les aperçus temporaires de difficulté restent temporaires.

Dans **Bibliothèque**, utilise la loupe pour chercher un titre, un artiste ou un tempo. Bascule entre les pochettes et la liste en haut à droite. Le cœur ajoute un favori. Le menu **•••** et le clic droit permettent de modifier le titre et l’artiste, de choisir une pochette, de gérer les playlists ou de réanalyser.

**Réduire** garde le morceau ouvert en bas de l’écran pendant que tu parcours la bibliothèque. Clique sur son nom pour revenir au lecteur. Le curseur de droite règle le volume.

## Afficher les pochettes

À l’import d’un nouveau fichier audio compatible, Orpheus essaie d’extraire une image intégrée. Les sessions HTML et les anciens titres peuvent utiliser la recherche manuelle. Ouvre **•••**, vérifie les mots de recherche et clique sur **Rechercher**. Seuls les termes saisis sont envoyés au catalogue Apple pour cette recherche. Sélectionne un album pour télécharger sa pochette. Le titre reste modifiable séparément. Si aucun visuel n’est disponible, une illustration locale apparaît.

Les pochettes sont mises en cache localement dans **ui/covers**. Elles sont indépendantes des archives musicales et du code source. Pour une migration complète, conserve aussi ce dossier. Les quatre albums reconnus par défaut sont Hotel California, Back to Black, Thriller et Out of the Blue. La correspondance par titre peut être corrigée dans le menu du morceau.

## Jouer et s’entraîner

- **Jouer** dégage la partition et la batterie. Le bouton rond en bas ou la touche Espace lance la lecture.
- **Entraînement** ouvre un résumé. Sélectionne une plage de mesures, la vitesse, le niveau, le décompte et le métronome. Les onglets du panneau donnent accès à Boucles, Mixage, Tempo, Affichage, Adapter et Studio.
- **Affichage** permet de choisir le fond de partition, les noms des éléments, l’anticipation lumineuse et la taille de la batterie. La vue est celle du batteur, avec le module central, la pédale de charleston à gauche et la grosse caisse à droite.
- **Modifier** ouvre l’éditeur. Pour les morceaux analysés en Studio avec indices de confiance, le bouton **Vérifier les frappes** rejoint la réécoute assistée.
- Les sections au-dessus de la forme d’onde sont cliquables. **F** active le plein écran. **A** et **B** définissent les bornes, **L** bascule la boucle, **G** le guide, **M** le clic. Ces raccourcis sont disponibles hors édition et hors saisie.

## Mixer

Le bouton **Mixage** en bas ouvre la console. Chaque tranche possède un panoramique horizontal, un curseur de volume vertical et un indicateur de niveau. **M** coupe le son et **S** isole une ou plusieurs pistes pendant que la console est ouverte. Ils sont relâchés à la fermeture. Le mode Original utilise la piste intégrale. Modifie Musique ou Batterie pour activer les pistes séparées. **Réglages fins** donne accès aux commandes détaillées.

## Personnaliser

Dans **Réglages → Apparence**, choisis le thème, la couleur, le prénom facultatif, la taille des menus et les animations. Les valeurs par défaut du lecteur concernent les morceaux ouverts pour la première fois. **Moteur et GPU** et **Stockage** mènent aux réglages avancés de la V1.6. Pour conserver une copie de la bibliothèque, utilise **Créer une copie**.


## Essayer Studio sur un morceau existant

1. Lance Orpheus depuis le Bureau. Sous la pochette, clique sur **••• → Réanalyser**. Le lecteur continue de fonctionner avec les titres déjà importés.
2. Choisis **Studio · qualité**. Si tu as conservé le fichier source de la même édition du morceau, indique-le pour éviter une nouvelle compression en entrée. Sinon, laisse le champ vide. Orpheus utilise la piste originale de la session, qui est déjà compressée. Une différence de durée supérieure à une demi-seconde est refusée. Deux éditions de même durée peuvent malgré tout avoir un décalage.
3. Pour un premier essai, laisse les quatre cases cochées. Chaque élément décoché reste inchangé. Pour conserver des repères manuels, décoche **Structure et repères**. Tu peux aussi recalculer la structure seule.
4. Laisse la fenêtre ouverte. Dans la comparaison, choisis **Écouter et voir** de chaque côté. Le lecteur démarre en batterie seule. Vérifie le même passage dans les deux versions et clique sur **Retour**. La comparaison est en lecture seule. La proposition reste disponible via **Réanalyser**.
5. Choisis **Écarter la proposition** ou **Sauvegarder et remplacer**. Avant remplacement, Orpheus archive la bibliothèque. La nouvelle analyse devient la référence. Fidèle, Simplifiée et Personnelle gardent leurs propres notes et leur tempo. Vérifie leur synchronisation avec les nouvelles pistes. Les validations de frappes sont remises à zéro si les notes sont recalculées.

## Vérifier les frappes

Dans le lecteur, ouvre **Entraînement → Studio**. L’affichage coloré est facultatif. L’indice résume la concordance entre trois détections, leur précision temporelle et certaines ambiguïtés d’instrument. Les passes partagent des modèles et peuvent se tromper ensemble. Il ne s’agit pas d’une probabilité de réussite.

- Choisis **Faible** pour commencer par les indices inférieurs à 50. **À vérifier** affiche les indices inférieurs à 75. **Toutes** inclut toutes les frappes qui n’ont pas été traitées.
- Les flèches changent de frappe. **Écouter à 65 %** boucle sur la batterie isolée autour de la note. **Revenir à mon écoute** restaure le mix, la vitesse, le passage et la position précédents, en pause.
- **Valider** classe la note sans la modifier. **Corriger** remplace l’instrument ou retire la note dans Fidèle, en conservant l’analyse d’origine. La première alternative est une suggestion parmi les instruments souvent confondus. Pour affiner la position ou la technique, utilise **Modifier**. **Revoir** remet les validations en attente et garde les corrections.
- Si ta session date d’une version antérieure, lance une réanalyse Studio avec **Frappes et techniques** pour obtenir ces indices.

## Travailler une section

Dans **Studio**, utilise les flèches ou la liste pour rejoindre une section. Les repères apparaissent sur la forme d’onde. **Boucler** répète le passage. **Simplifier ce passage** démarre au niveau 2, que tu peux changer dans Adapter.

Les noms, les limites et le swing sont des estimations. Les anciens morceaux proposent des repères simples en attendant la réanalyse. Ouvre **Modifier les repères** pour renommer une partie, changer son début en secondes, couper au curseur ou retirer une limite. Le premier repère commence à zéro. Les repères suivants définissent la fin de chaque partie.

## Régler la batterie guide et le tempo

Active **♪ Guide**. Dans **Studio**, sélectionne un instrument pour ajuster son volume et sa position stéréo. La réverbération est commune. **Varier les frappes** introduit de faibles variations de hauteur et de volume, sans changer les instants. Ces effets sont désactivés au départ. **Mixage** permet de choisir **Avec musique** ou **Guide seul**. Le guide suit la partition affichée, y compris les adaptations.

Dans **Modifier → Calage**, choisis une variante modifiable. Sélectionne 3/4, 4/4 ou 6/8, puis **Appliquer la signature**. Le changement concerne toute la variante. Il conserve les instants des frappes et remplace les points d’ancrage après confirmation. En 6/8, le BPM correspond à la noire pointée et le clic suit les six croches. La détection automatique part du 4/4. Les changements de signature en cours de morceau ne sont pas pris en charge dans une seule variante.

## Réglages, calcul et sauvegardes

**Réglages** se trouve en bas à gauche. Studio est le mode initial. Standard et Détaillée restent disponibles. Le moteur utilise CUDA pour la séparation si la mémoire disponible le permet. La reconnaissance des frappes et la grille restent sur le processeur. Le budget vidéo est appliqué aux moteurs séparément. Le pilote et les bibliothèques peuvent occuper de la mémoire supplémentaire. Si une analyse échoue sur le GPU, Orpheus la retente sur le processeur.

**Modèles et diagnostic** vérifie les quatre empreintes et peut télécharger les versions prévues par Orpheus. Le test de calcul mesure vingt produits matriciels. Pour connaître la durée réelle, consulte **Dernières analyses**. Le démarrage sur GPU peut prendre un moment. Les réglages de volume et de vitesse ne changent pas les préférences des titres déjà ouverts.

**Créer une copie** archive tous les morceaux, les variantes, les playlists, la progression et les préférences. Les modèles, l’environnement GPU et les propositions non validées restent en dehors des archives. **Restaurer** revient à l’état choisi après création d’une nouvelle copie. Les chemins des dossiers actuels sont conservés. Une archive peut occuper presque autant de place que la bibliothèque. La sauvegarde avant chaque import est facultative. Pour changer le stockage musical, indique un nouveau dossier sur un disque local et enregistre. La copie d’origine reste disponible.

Garde ces archives privées. Ferme les autres fenêtres Orpheus avant une restauration. Pour une copie externe, conserve un fichier ZIP du dossier indiqué dans **Stockage**. Pour le retrouver dans l’application, remets-le dans le dossier des archives sous son nom d’origine.


## Adapter la partition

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

- **Standard** conserve le moteur de la V1.4.
- **Studio** est le mode par défaut. Il combine deux séparateurs et trois détections avant le recalage du tempo et l’estimation des techniques. Sa durée dépend du matériel. Les notes faibles, toms et cymbales restent à vérifier.
- **Détaillée** utilise le modèle HTDemucs FT spécialisé pour la batterie, avec des blocs superposés à 50 %. La reconnaissance conserve OAF Drums et ADTOF. Un recalage fin cherche les attaques nettes autour des frappes détectées. Le calcul est plus long et ne garantit pas moins d’erreurs.
- Choisis le mode à côté d’**Importer** avant de sélectionner un fichier audio. Les anciennes sessions HTML réutilisent leur analyse. Les morceaux existants restent tels quels. Pour comparer, clique sur **••• → Réanalyser** sous la pochette.
- La banque de sons du guide est incluse. Le modèle supplémentaire est déjà présent sur le PC équipé. Sur une installation depuis les sources, le premier import détaillé télécharge environ 316 Mo supplémentaires. Les fichiers audio personnels ne sont pas envoyés au fournisseur des modèles.


## Corriger une partition avec l’éditeur

### Ta première correction

1. Ouvre un morceau et choisis **Batterie seule** pour repérer une frappe. Ralentis avec le sélecteur de vitesse.
2. Clique sur **Modifier**. La portée et la grille montrent une mesure à la fois. Les flèches autour du numéro permettent de changer de mesure.
3. Choisis **Fidèle**. Clique sur une note ou une case colorée, puis change son instrument dans **Note**. Pour corriger un décalage, utilise **−1 ms** ou **+1 ms**.
4. Clique sur **Voir l’original**, puis reviens à la variante pour comparer les indications. Le bouton **Original** en haut règle uniquement l’écoute audio.
5. Attends la mention **Enregistré** et clique sur **Terminer**. La variante choisie pilote désormais la partition et la batterie animée.

L’éditeur modifie les indications de jeu, le placement des frappes et la grille du métronome. Tu entends toujours l’enregistrement d’origine ou ses pistes séparées. Active le guide pour écouter les corrections.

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

Pour sauvegarder tes variantes et les morceaux ensemble, utilise **Créer une copie** dans les réglages.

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

Les données musicales et les sauvegardes sont privées. Le dossier des morceaux est configurable. Utilise une seule fenêtre à la fois.

## Sources

Cette archive est destinée au développement. L’installation locale comprend déjà les dépendances. Pour exécuter les sources séparément, extraire dans un dossier accessible en écriture, utiliser Windows x64, Python 3.12 et Edge ou Chrome. Créer un environnement virtuel et lancer depuis le dossier extrait

    python -m pip install -r requirements.txt
    python orpheus.py

Sur une installation neuve, la première analyse nécessite une connexion pour télécharger les modèles dans models. Les modèles et le runtime Python ne sont pas inclus dans les sources. Le lecteur de bureau se trouve dans ui/player.html. Le fichier player.html à la racine conserve le modèle d’export autonome. Exécuter build.py avec Pillow pour reconstruire l’icône. Les exercices sont inclus dans ui/practice. Pour les reconstruire, exécuter exercises.py depuis un dossier contenant le pack Big Rusty WAV sous le nom kit.zip avec scipy, soundfile, numpy et imageio-ffmpeg.

### Accélération NVIDIA facultative depuis les sources

Sur Windows x64 et Python 3.12, installe d’abord les dépendances ci-dessus. Pour ajouter PyTorch 2.8.0 CUDA 12.8 et ONNX Runtime GPU 1.23.2 dans un sous-dossier séparé, lance la commande suivante avec un pilote NVIDIA compatible et au moins 13 Go libres pendant le téléchargement.

    python install_gpu.py

Les paquets vérifiés sont extraits dans gpu. Ils ne sont pas inclus dans le ZIP des sources. Le calcul CPU reste disponible. L’option **Utiliser le GPU si disponible** et le test de calcul sont dans les réglages.

## Crédits

- Séparation détaillée [HTDemucs FT Drums, export ONNX de StemSplitio](https://huggingface.co/StemSplitio/htdemucs-ft-onnx) · [Demucs](https://github.com/facebookresearch/demucs).
- Batterie guide sur échantillons Big Rusty CC0, banque locale dans ui/kit.json.


- Détection et séparation reprises d’Orpheus 1.1 : Hybrid Demucs, Onsets and Frames Drums et ADTOF.
- https://github.com/pytorch/audio/blob/v2.8.0/src/torchaudio/models/_hdemucs.py (licence MIT dans hd.py)
- https://huggingface.co/thebluescreen/oaf-drums-onnx
- https://huggingface.co/thebluescreen/adtof-drums-onnx
- Exercices originaux, sons Big Rusty CC0 https://audizer.com/free-drum-kits/big-rusty/
- Disposition inspirée de la Roland HD-3 pour droitier.

