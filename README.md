# Orpheus 1.1 · Batterie

[**Lancer Orpheus 1.1 dans Google Colab**](https://colab.research.google.com/github/Gab-brt/Orpheus/blob/main/Batterie.ipynb) · [Démo à enregistrer sur son ordinateur](https://raw.githubusercontent.com/Gab-brt/Orpheus/main/Demo.html)

## Préparer un morceau

Ouvre le lien Colab ci-dessus ou importe le fichier Batterie.ipynb dans Google Colab. Lance la cellule et sélectionne le morceau avec batterie (MP3, WAV, FLAC ou M4A, 4 secondes à 10 minutes). Le calcul utilise un GPU si disponible. Choisis uniquement un fichier que tu peux envoyer à Google. Aucune clé API nécessaire.

Télécharge la session HTML et ouvre-la dans Chrome ou Edge. Garde-la sur ton ordinateur, elle contient les trois pistes et fonctionne hors ligne. Évite de la publier. Supprime ensuite l'environnement Colab.

## Jouer

- Espace lance ou met en pause la lecture. Déplace la barre du bas pour réécouter un passage.
- Change la vitesse entre 25 et 100 % pendant la lecture. Le navigateur conserve la hauteur musicale. Le tempo affiché tient compte de la vitesse. Les temps du lecteur indiquent la position dans le morceau d'origine.
- Sur ordinateur, la portée reste fixe pendant quatre mesures. Le curseur traverse la ligne entière. Les fenêtres étroites affichent une ou deux mesures.
- La partition est regroupée à la double croche, en 4/4. Les frappes gardent leur horaire précis sur le kit. Des notes proches peuvent donc partager le même emplacement sur la portée.
- La disposition suit le [schéma Roland HD-3](https://cdn.roland.com/assets/media/pdf/HD-3_OM.pdf#page=9) pour droitier. Les toms 1 et 2 sont au centre, le 3 à droite, la pédale de charleston à gauche et la grosse caisse à droite.
- Les toms sont estimés à partir de la résonance des coups détectés. Un son de charleston bref éclaire aussi la pédale gauche pendant au maximum 320 ms. C'est une indication de fermeture probable, sans détection de coup de pied indépendant. Une pédale éteinte ne signifie pas nécessairement un charleston ouvert. Aucun signal MIDI n'est utilisé.
- La séparation, le tempo, la position des barres de mesure, les cymbales, les roulements et les nuances peuvent comporter des erreurs.

## Exécution locale facultative

Avec Python 3.12 dans un environnement virtuel et un terminal ouvert dans le dossier décompressé, utiliser des chemins de sortie libres.

```
python -m pip install -r requirements.txt
python engine.py "chanson.mp3" "Session.html"
python engine.py "ancienne-session-v1.html" "Session-1.1.html"
```

La dernière commande met à niveau une session Orpheus V1 de confiance. Elle conserve les deux pistes, les dates de frappe et les temps, puis reconstitue le mix complet. N'utiliser que ses propres sessions. Le notebook autonome contient une copie compressée des fichiers engine.py, hd.py et player.html. Toute évolution des sources doit aussi être reportée dans le notebook.

## Crédits

- [Hybrid Demucs](https://docs.pytorch.org/audio/stable/generated/torchaudio.pipelines.HDEMUCS_HIGH_MUSDB_PLUS.html), [code de hd.py sous licence MIT](https://github.com/pytorch/audio/blob/v2.8.0/src/torchaudio/models/_hdemucs.py)
- [Onsets and Frames Drums](https://huggingface.co/thebluescreen/oaf-drums-onnx) et [ADTOF](https://huggingface.co/thebluescreen/adtof-drums-onnx)
- Démo originale à 108 bpm, échantillons [Big Rusty CC0](https://audizer.com/free-drum-kits/big-rusty/).

