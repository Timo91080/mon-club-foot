
from donnees import equipe_a, equipe_b
from match import Match
import json




    


print("Nom de l'équipe :", equipe_a.nom)
print("Force de l'équipe :", equipe_a.force_equipe())
tireur = equipe_a.choisir_tireur()

print("Tireur choisi :", tireur.nom, ":", "Peut marquer :", tireur.tirer())


for joueur in equipe_a.joueurs:
    print("Nom du joueur :", joueur.nom, ":", "Niveau :", joueur.niveau_joueur(), ":", "Peut jouer :", joueur.peut_jouer())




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


