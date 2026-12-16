from equipe import Equipe
from joueur import Joueur
from match import Match
import json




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


print("Nom de l'équipe :", equipe_a.nom)
print("Force de l'équipe :", equipe_a.force_equipe())
tireur = equipe_a.choisir_tireur()

print("Tireur choisi :", tireur.nom, ":", "Peut marquer :", tireur.tirer())


for joueur in equipe_a.joueurs:
    print("Nom du joueur :", joueur.nom, ":", "Niveau :", joueur.niveau_joueur(), ":", "Peut jouer :", joueur.peut_jouer())



equipe_b = Equipe("Équipe B")
equipe_b.ajouter_joueur(Joueur("Kane", "Attaquant", 25, 1.78, False, 95, 90, 85, 60))
equipe_b.ajouter_joueur(Joueur("Sterling", "Attaquant", 26, 1.78, False, 90, 88, 82, 65))
equipe_b.ajouter_joueur(Joueur("Lewandowski", "Attaquant", 36, 1.70, False, 85, 92, 91, 40))
equipe_b.ajouter_joueur(Joueur("Salah", "Attaquant", 29, 1.87, False, 88, 93, 81, 45))
print("Nom de l'équipe :", equipe_b.nom)
print("Force de l'équipe :", equipe_b.force_equipe())



points = {equipe_a.nom: 0, equipe_b.nom: 0} 


for _ in range(10):  # Simuler 10 matchs 
     match = Match(equipe_a, equipe_b)
     match.jouer()
     gagnant = match.resultat()


     if gagnant:
         points[gagnant.nom] += 3
         print(f" Le gagnant est : {gagnant.nom}")
     else:
         points[equipe_a.nom] += 1
         points[equipe_b.nom] += 1
         print("Match nul entre", equipe_a.nom, "et", equipe_b.nom)

print("Points après 10 matchs :")
for nom, pts in points.items(): 
    print(f"{nom} : {pts} points")

print(equipe_a.en_dict())
print(json.dumps(equipe_b.en_dict(), indent=2, ensure_ascii=False))


