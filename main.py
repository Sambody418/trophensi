import sys
import music_part
from PySide6.QtCore import QTimer
from PySide6.QtWidgets import (
    QApplication, QWidget, QGridLayout, QPushButton, QLabel, QLineEdit, QCheckBox, 
)
app = QApplication()
fenetre = QWidget()
fenetre.setWindowTitle("FlPython")
liste_button_cc = []
liste_button_gc = []
liste_button= [liste_button_cc,liste_button_gc]
grille = QGridLayout()

correspondance = ["cc","gc"]

def maj():
	for i in range(len(liste_button)):
		mesure = []
		for j in liste_button[i]:
			if j.isChecked(): mesure.append(1)
			else: mesure.append(0)
		mesure_cible = "mesure_" + correspondance[i]
		setattr(music_part,mesure_cible,mesure)


for i in range(4):
	button = QPushButton(str(i))
	button.setCheckable(True)
	liste_button_cc.append(button)
	grille.addWidget(button,0,i)

for i in range(4):
	button = QPushButton(str(i))
	button.setCheckable(True)
	liste_button_gc.append(button)
	grille.addWidget(button,1,i)

timer = QTimer()
timer.timeout.connect(maj,music_part.boucle ) 
timer.timeout.connect(music_part.boucle )
timer.setInterval(50)
timer.start()

fenetre.setLayout(grille)
fenetre.show()

sys.exit(app.exec())
