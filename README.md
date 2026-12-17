# Trophée NSI — v2

Petit séquenceur rythmique en Python réalisé dans le cadre du programme **NSI**.
L'application affiche une grille de deux lignes de quatre temps : la première
ligne déclenche la **caisse claire**, la seconde la **grosse caisse**. La mesure
est jouée en boucle à **120 BPM**.

Cette version 2 remplace l'interface Tkinter de la v1 par une interface
**PySide6 (Qt)**.

## Fonctionnalités

- Interface graphique Qt avec **PySide6**
- Mesure de **4 temps** (grille `4 × 2`)
- Activation indépendante de chaque son sur chaque temps
- Lecture rythmée à **120 BPM** (une noire = 500 ms)
- Deux sons inclus : caisse claire et grosse caisse
- Synchronisation en temps réel entre l'interface et le séquenceur via un `QTimer` (50 ms)

## Technologies

- Python 3
- [PySide6](https://pypi.org/project/PySide6/) pour l'interface graphique
- [pygame](https://pypi.org/project/pygame/) pour la lecture des fichiers audio

## Structure du projet

```text
trophensi/
├── .gitignore
├── README.md
├── main.py          # fenêtre Qt, grille de boutons, QTimer
├── music_part.py    # tempo, boucle rythmique, lecture des sons
└── sounds/
    ├── caisse_claire.mp3
    └── grosse_caisse.mp3
```

## Installation

```bash
git clone https://github.com/Sambody418/trophensi.git
cd trophensi
pip install PySide6 pygame
```

## Lancement

Depuis la **racine du dépôt** (les sons sont chargés avec le chemin
`./sounds/...`) :

```bash
python main.py
```

## Utilisation

1. Lancez `main.py`.
2. La fenêtre **FlPython** affiche deux lignes de quatre boutons (`0` à `3`).
3. Activez des boutons de la première ligne pour la **caisse claire**.
4. Activez des boutons de la seconde ligne pour la **grosse caisse**.
5. Le séquenceur parcourt les quatre temps en boucle à 120 BPM.

## Organisation du code

- **`main.py`** : crée l'application Qt, la fenêtre, les deux lignes de boutons
  cochables et le `QTimer`. La fonction `maj()` recopie l'état des boutons dans
  les listes `mesure_cc` et `mesure_gc` du module `music_part` (via la table de
  correspondance `["cc", "gc"]` et `setattr`).
- **`music_part.py`** : initialise `pygame.mixer`, charge les deux sons, calcule
  la durée d'une noire à partir du `BPM` et, à chaque nouvelle noire, joue les
  sons actifs du temps courant (`indicateur` qui boucle de 0 à 3).
- **`sounds/`** : fichiers audio utilisés par l'application.

## Changements par rapport à la v1

| | v1 | v2 |
|---|---|---|
| Interface | Tkinter (`Checkbutton` + `IntVar`) | PySide6 (`QPushButton` cochable + `QGridLayout`) |
| Fichiers | `win.py`, `music_part.py`, `verif.py` | `main.py`, `music_part.py` |
| Synchronisation | une fonction de rappel par ligne (`sync_cc`, `sync_gc`) | une seule fonction `maj()` |
| Boucle rythmique | `window.after(500, boucle, window)` | `QTimer` à 50 ms |
| Numérotation des temps | `1` à `4` | `0` à `3` |
| Chemins audio | `../sounds/...` | `./sounds/...` |
| Lancement | `cd v1 && python win.py` | `python main.py` (racine du dépôt) |
| Dépendance GUI | Tkinter | PySide6 |

Le module `verif.py` de la v1 (boucle d'attente sur l'existence de la fenêtre)
a été supprimé : Qt gère lui-même sa boucle d'événements.

## Auteur

Projet réalisé par **Sambody418** dans le cadre de l'enseignement de spécialité NSI.
