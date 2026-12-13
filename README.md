# Orpheus · Batterie V1

Orpheus transforme un morceau en lecteur HTML autonome avec trois modes d'écoute (original reconstitué, batterie seule, sans batterie), une partition, un curseur et une batterie animée.

[**Ouvrir Orpheus dans Google Colab**](https://colab.research.google.com/github/Gab-brt/Orpheus/blob/main/Batterie.ipynb) · [Démo à enregistrer sur son ordinateur](https://raw.githubusercontent.com/Gab-brt/Orpheus/main/Demo.html)

## Essayer un morceau

1. Prépare un fichier audio que tu peux envoyer à Google Colab (MP3, WAV, FLAC ou M4A, de 4 secondes à 10 minutes). Utilise le mix complet avec batterie. Les liens de streaming ne sont pas pris en charge.
2. Ouvre le notebook avec le lien ci-dessus. Pour accélérer le calcul, choisis si possible un GPU dans le menu Exécution. Le CPU fonctionne également.
3. Lance la cellule ▶ et sélectionne un seul fichier. Laisse l'onglet ouvert pendant le téléchargement des modèles et l'analyse.
4. Ouvre le fichier HTML téléchargé dans Chrome ou Edge. Si nécessaire, récupère-le dans le volet Fichiers de Colab.
5. Commence par écouter la batterie seule en suivant la portée. Passe ensuite en mode **Sans batterie** pour jouer au casque. La barre d’espace commande la lecture.

Garde la session sur ton ordinateur pour la rejouer hors ligne. Elle contient l'audio. **Ne la publie pas dans ce dépôt public.** Supprime l'environnement d’exécution Colab après récupération. Aucune clé API nécessaire.

## Fonctionnement et limites

Hybrid Demucs sépare la batterie. Onsets and Frames analyse la piste isolée et ADTOF analyse le mix. Les deux détections sont combinées. Le lecteur suit les horaires des frappes, la portée les regroupe à la double croche en 4/4. Les toms sont regroupés. Des erreurs de tempo, de premier temps ou d'identification des cymbales sont possibles.

La démo de huit mesures à 108 bpm est une composition de test avec des sons [Big Rusty, CC0](https://audizer.com/free-drum-kits/big-rusty/). Pour la lire, enregistre le fichier HTML puis ouvre-le dans le navigateur.

## Sources

- engine.py et player.html contiennent l’analyse et le lecteur.
- hd.py provient de PyTorch Audio et conserve sa licence MIT.
- Batterie.ipynb est autonome. colab.py reprend sa cellule et contient une copie compressée des sources. Les modifications des fichiers séparés ne sont pas automatiquement répercutées dans le notebook.
- [Installation locale, notation et crédits des modèles](LISEZMOI.txt).
