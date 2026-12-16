from tkinter import Tk, Label, Button, Checkbutton, IntVar
import music_part
from itertools import cycle

class MyWindow(Tk):
	def sync_cc(self):
			nv_liste = []
			for i in range(len(self.var_list_cc)):
				nv_liste.append(self.var_list_cc[i].get())
				print("cc", nv_liste)
			music_part.mesure_cc = nv_liste
				
	def sync_gc(self):
			nv_liste = []
			for i in range(len(self.var_list_gc)):
				nv_liste.append(self.var_list_gc[i].get())
				print("gc", nv_liste)
			music_part.mesure_gc = nv_liste
				
	def __init__(self):
		super().__init__()
		
		self.var_list_cc= []
		for i in range(4): 
			self.var_list_cc.append(IntVar(value=0))
		self.var_list_gc= []
		for i in range(4): 
			self.var_list_gc.append(IntVar(value=0))
		
		for i in range(len(self.var_list_cc)):
			Checkbutton(
				self,
				text=i+1,
				variable=self.var_list_cc[i],
				indicatoron=False,
				command = lambda : self.sync_cc(),
				selectcolor="#4CAF50",  # Couleur quand il est activé
				width=4,
			).grid(column=i, row=0)
			
		for i in range(len(self.var_list_gc)):
			Checkbutton(
				self,
				text=i+1,
				variable=self.var_list_gc[i],
				indicatoron=False,
				command = lambda : self.sync_gc(),
				selectcolor="#4CAF50",  # Couleur quand il est activé
				width=4,
			).grid(column=i, row=1)
		
		# On dimensionne la fenêtre (400 pixels de large par 400 de haut).
		self.geometry("400x400")

			# On ajoute un titre à la fenêtre
		self.title("FlPython")

window = MyWindow()
window.after(500,music_part.boucle, window)
window.mainloop()

