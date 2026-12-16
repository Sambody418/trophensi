# Trophée NSI

**Trophée NSI** est une petite application rythmique en Python réalisée dans le cadre du programme NSI. Elle permet de programmer une mesure à quatre temps avec une caisse claire et une grosse caisse, puis de l’écouter en boucle.

## Fonctionnalités

- Interface graphique avec **Tkinter**
- Mesure composée de **4 temps**
- Activation indépendante des sons pour chaque temps
- Lecture rythmée à **120 BPM**
- Deux sons inclus : caisse claire et grosse caisse
- Synchronisation en temps réel entre l’interface et le séquenceur

## Technologies

- Python 3
- Tkinter pour l’interface graphique
- Pygame pour la lecture des fichiers audio

## Structure du projet

```text
trophensi/
├── README.md
├── sounds/
│   ├── caisse_claire.mp3
│   └── grosse_caisse.mp3
└── v1/
    ├── music_part.py
    ├── verif.py
    └── win.py
```

## Installation

Depuis un terminal, clone le dépôt puis installe Pygame :

```bash
git clone https://github.com/Sambody418/trophensi.git
cd trophensi
pip install pygame
```

Tkinter est généralement fourni avec Python. Sur certaines distributions Linux, il peut être nécessaire de l’installer avec :

```bash
sudo apt install python3-tk
```

## Lancement

Depuis la racine du dépôt :

```bash
cd v1
python win.py
```

## Utilisation

1. Lancez l’application.
2. La fenêtre affiche deux lignes de quatre boutons numérotés.
3. Activez les boutons de la première ligne pour jouer la caisse claire.
4. Activez les boutons de la deuxième ligne pour jouer la grosse caisse.
5. Le séquenceur parcourt les quatre temps en boucle à 120 BPM.

## Organisation du code

- `win.py` crée la fenêtre Tkinter et les boutons du séquenceur.
- `music_part.py` gère le tempo, la boucle rythmique et la lecture des sons.
- `verif.py` conserve une vérification liée à l’état de la fenêtre.
- `sounds/` contient les fichiers audio utilisés par l’application.

## Auteur

Projet réalisé par **Sambody418** dans le cadre de NSI.
