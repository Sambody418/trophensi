from PySide6.QtCore import QTimer,Qt
from PySide6.QtWidgets import *
import music_part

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

for i in range(8):
	button = QPushButton(str(i))
	button.setCheckable(True)
	liste_button_cc.append(button)
	grille.addWidget(button,0,i)

for i in range(8):
	button = QPushButton(str(i))
	button.setCheckable(True)
	liste_button_gc.append(button)
	grille.addWidget(button,1,i)
