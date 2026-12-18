import sys
from PySide6.QtCore import QTimer,Qt
from PySide6.QtWidgets import *
app = QApplication()
import music_part, grids_script, barre_outils
fenetre = QMainWindow()
fenetre.resize(800, 600)
fenetre.setWindowTitle("FlPython")
barre_outils.recup_fenetre(fenetre)
layout_principal = QVBoxLayout()


fenetre.addToolBar(barre_outils.barre_outil_layout)


timer = QTimer()
timer.timeout.connect(grids_script.maj,music_part.boucle ) 
timer.timeout.connect(music_part.boucle )
timer.setInterval(50)
timer.start()

zone_centrale = QWidget()
layout_centrale = QHBoxLayout()
zone_centrale.setLayout(layout_centrale)
a_ajoute_layout =[grids_script.grille]
for l in a_ajoute_layout:
	layout_centrale.addLayout(l)
	
fenetre.setCentralWidget(zone_centrale)
fenetre.show()
sys.exit(app.exec())
