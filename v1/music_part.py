import pygame
from itertools import cycle
pygame.mixer.init()
clock = pygame.time.Clock()

cc = pygame.mixer.Sound("../sounds/caisse_claire.mp3")
gc = pygame.mixer.Sound("../sounds/grosse_caisse.mp3")
BPM = 120
DUREE_NOIRE_MS = 60000.0 / BPM

mesure_cc = [0,0,0,0]
mesure_gc = [0,0,0,0]
indicateur = -1


temps_depart = pygame.time.get_ticks()
derniere_noire = -1
def limite_pour_indicateur(var):
	if var > 3 : var =0
	return var
	
def boucle(window):
	
	global derniere_noire
	global indicateur
	print(mesure_cc)
	
	temps_ecoule = pygame.time.get_ticks() - temps_depart

    # 2. Calcul du numéro de la noire actuelle
	noire_actuelle = int(temps_ecoule // DUREE_NOIRE_MS)

    # 3. Si on est passé à une nouvelle noire, on appelle la fonction
	if noire_actuelle > derniere_noire:
		derniere_noire = noire_actuelle
		indicateur += 1
		indicateur = limite_pour_indicateur(indicateur)

		
		print(indicateur)
		if mesure_cc[indicateur] == 1:
			cc.play()
		if mesure_gc[indicateur] == 1:
			gc.play()
	window.after(500, boucle, window)


		
