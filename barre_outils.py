from PySide6.QtCore import QTimer,Qt
from PySide6.QtWidgets import *
import music_part

def changer_tempo():
	text = champ_texte_tempo.text()
	if text != "":
		music_part.BPM = int(text)
	
champ_texte_tempo = QLineEdit()
champ_texte_tempo.textChanged.connect(changer_tempo)

def recup_fenetre(w):
	global  fenetre,popup_reglage,layout_popup_reglage
	fenetre = w
	popup_reglage = QWidget(fenetre, Qt.WindowType.Popup)
	
	layout_popup_reglage = QVBoxLayout()
	layout_popup_reglage.addStretch()
	popup_reglage.setLayout(layout_popup_reglage)
	popup_reglage.setStyleSheet("""
		QWidget {
			border: 1px solid #555555;
			border-radius: 6px;
		}
	""")
	tempo_layout = QHBoxLayout()
	tempo_layout.addWidget(QLabel("Tempo du projet:"))
	tempo_layout.addWidget(champ_texte_tempo)
	
	layout_popup_reglage.addLayout(tempo_layout)



def ouvrir_reglage():
	print("reglage")
	popup_reglage.resize(fenetre.width()/2, fenetre.height()/2)
    
	centre_fenetre = fenetre.geometry().center()
	x = centre_fenetre.x() - (popup_reglage.width() // 2)
	y = centre_fenetre.y() - (popup_reglage.height() // 2)
    
	popup_reglage.move(x, y)
	popup_reglage.show()



barre_outil_layout =QToolBar()
barre_outil_layout.setMovable(False)
fichier_button = QPushButton("Fichier")
menu_fichier = QMenu()
menu_fichier.addAction("Tout effacer")
menu_fichier.addAction("Sauvegarder")
menu_fichier.addAction("Charger")
menu_fichier.addAction("Reglage", ouvrir_reglage)
fichier_button.setMenu(menu_fichier)
barre_outil_layout.addWidget(fichier_button)
