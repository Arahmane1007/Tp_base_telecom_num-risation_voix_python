# TP Python - Numerisation de la voix avec `sounddevice`

## Objectif (partie Python uniquement)

Ce TP reproduit en Python l'enregistrement de la voix en **mode mono** pendant **10 secondes** avec deux frequences d'echantillonnage :

- `8000 Hz`
- `44100 Hz`

La quantification est faite sur **256 niveaux** (soit **8 bits par echantillon**), puis les signaux sont exportes en `.wav`.

Le script permet de comparer :

- la **qualite audio** (bande passante utile)
- la **taille des fichiers** produits

## Prerequis

- Python `>= 3.11`
- [`uv`](https://docs.astral.sh/uv/) installe
- Un microphone fonctionnel (et autorise pour l'application)

## Demarrage du projet avec `uv`

Depuis le dossier [tp_python](tp_python) :

```powershell
uv sync
uv run main.py
```

Ce que fait le script :

1. Enregistre 10 s en mono a `8000 Hz`
2. Sauvegarde `enregistrement_8kHz.wav`
3. Enregistre 10 s en mono a `44100 Hz`
4. Sauvegarde `enregistrement_44.1kHz.wav`

## Resultats attendus

Deux fichiers WAV doivent etre generes dans le dossier du projet :

- `enregistrement_8kHz.wav`
- `enregistrement_44.1kHz.wav`

## Analyse a faire (Python)

### 1) Taille des fichiers

Comme on est en mono avec 8 bits (1 octet) par echantillon :

- Taille brute theorique = `frequence * duree * 1 octet`

Pour 10 secondes :

- `8000 Hz` : `8000 * 10 = 80 000 octets` (plus entete WAV)
- `44100 Hz` : `44100 * 10 = 441 000 octets` (plus entete WAV)

Le fichier `44.1 kHz` est donc environ **5,5 fois plus gros** que celui a `8 kHz`.

### 2) Qualite audio

- `8 kHz` : qualite parole basique (type telephonie), moins de details
- `44.1 kHz` : meilleure fidelite, plus de details et meilleure restitution des hautes frequences

## Conclusion (basee cours + pratique Python)

Avec une quantification identique (8 bits), **augmenter la frequence d'echantillonnage** ameliore la qualite percue mais **augmente fortement la taille** du fichier.

Ce TP Python valide le compromis classique :

- **qualite audio** vs **cout de stockage**.
