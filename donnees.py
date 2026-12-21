from joueur import Joueur
from equipe import Equipe


doue = Joueur("Doué", "Attaquant", 21, 1.80, True, 85, 85, 81, 70)

mbappe = Joueur("Mbappé", "Attaquant", 25, 1.78, False, 95, 90, 85, 60)
dembele = Joueur("Dembélé", "Attaquant", 26, 1.78, False, 90, 88, 82, 65)
messi = Joueur("Messi", "Attaquant", 36, 1.70, False, 85, 92, 91, 40)
ronaldo = Joueur("Ronaldo", "Attaquant", 39, 1.87, False, 88, 93, 81, 45)
neymar = Joueur("Neymar", "Attaquant", 32, 1.75, False, 91, 85, 87, 50)


equipe_a = Equipe("PSG")
equipe_a.ajouter_joueur(doue)
equipe_a.ajouter_joueur(mbappe)
equipe_a.ajouter_joueur(dembele)
equipe_a.ajouter_joueur(messi)
equipe_a.ajouter_joueur(ronaldo)
equipe_a.ajouter_joueur(neymar) 
equipe_a.ajouter_joueur(Joueur("Haaland", "Attaquant", 23, 1.94, False, 92, 91, 80, 55))
equipe_a.ajouter_joueur(Joueur("Kante", "Milieu", 32, 1.68, False, 92, 93, 95, 90))




equipe_b = Equipe("Équipe B")
equipe_b.ajouter_joueur(Joueur("Kane", "Attaquant", 25, 1.78, False, 95, 90, 85, 60))
equipe_b.ajouter_joueur(Joueur("Sterling", "Attaquant", 26, 1.78, False, 90, 88, 82, 65))
equipe_b.ajouter_joueur(Joueur("Lewandowski", "Attaquant", 36, 1.70, False, 85, 92, 91, 40))
equipe_b.ajouter_joueur(Joueur("Salah", "Attaquant", 29, 1.87, False, 88, 93, 81, 45))