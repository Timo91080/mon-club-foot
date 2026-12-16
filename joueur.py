import random 
import json

#Exercices 0-1

#nom = "Doué"
#poste = "Attaquant"
#age = 21
#taille = 1.80
#blesse = True
#vitesse = 85
#tir = 85
#passe = 81
#defense = 70




#def calculer_note_generale(vitesse, passe, tir, defense):
 #   """Calculer la note générale d'un joueur en fonction de ses statistiques."""
  #  note_generale = (vitesse + tir + passe + defense) / 4
   # return note_generale

#help(calculer_note_generale)


#note = calculer_note_generale(vitesse, passe, tir, defense)
    
#stat_autre_joueur = calculer_note_generale(82, 80, 78, 75)







#print("Nom du joueur :", nom)
#print("Poste du joueur :", poste)
#print("Âge du joueur :", age)
#print("Taille du joueur :", taille)
#print("Blessé :", blesse)
#print("Vitesse :", vitesse)
#print("Tir :", tir)
#print("Passe :", passe)
#print("Défense :", defense)
#print("Note générale :", note)
#print("Type de la note générale :", type(note))
#print("Statistique d'un autre joueur :", stat_autre_joueur)  


class Joueur:
    """Classe représentant un joueur de football."""

    def __init__(self, nom, poste, age, taille, blesse, vitesse, tir, passe, defense):
        """Initialiser les attributs du joueur."""
        self.nom = nom
        self.poste = poste
        self.age = age
        self.taille = taille
        self.blesse = blesse
        self.vitesse = vitesse
        self.tir = tir
        self.passe = passe
        self.defense = defense

    def tirer(self):
        """Determiner si le joueur marque ou non."""
        return random.random() < (self.tir / 100)  # Probabilité de marquer en fonction de la statistique de tir


    def note_generale(self):
         """Calculer la note générale du joueur en fonction de ses statistiques."""
         return (self.vitesse + self.tir + self.passe + self.defense) / 4
        

    def peut_jouer(self):
        """Determiner si le joueur peut jouer en fonction de son état de blessure."""
        return not self.blesse # si 


    def niveau_joueur(self):
        """Déterminer le niveau du joueur en fonction de sa note générale."""
        note = self.note_generale()
        if note >= 85:
           return "Star"
        elif note >= 78:
           return "Titulaire"
        else:
           return "Remplaçant"


    def en_dict(self):
        """Convvertir les attributs du joueur en dictionnaire."""
        return {
            "nom": self.nom,
            "poste": self.poste,
            "age": self.age,
            "taille": self.taille,
            "blesse": self.blesse,
            "vitesse": self.vitesse,
            "tir": self.tir,
            "passe": self.passe,
            "defense": self.defense,
            "note_generale": self.note_generale(),
            "niveau_joueur": self.niveau_joueur(),
        }

doue = Joueur("Doué", "Attaquant", 21, 1.80, True, 85, 85, 81, 70)

mbappe = Joueur("Mbappé", "Attaquant", 25, 1.78, False, 95, 90, 85, 60)
dembele = Joueur("Dembélé", "Attaquant", 26, 1.78, False, 90, 88, 82, 65)
messi = Joueur("Messi", "Attaquant", 36, 1.70, False, 85, 92, 91, 40)
ronaldo = Joueur("Ronaldo", "Attaquant", 39, 1.87, False, 88, 93, 81, 45)
neymar = Joueur("Neymar", "Attaquant", 32, 1.75, False, 91, 85, 87, 50)




#titulaires = [doue, mbappe, dembele, messi, ronaldo, neymar]





#print(len(titulaires))  # Affiche le nombre de joueurs dans la liste
#print(titulaires[0].nom)  # Affiche le nom du premier joueur de la liste
#print(titulaires[5].nom)  # Affiche le dernier joueur de la liste
#print(titulaires[2].note_generale())  # Affiche le troisième joueur de la liste

#titulaires.append(Joueur("Haaland", "Attaquant", 23, 1.94, False, 92, 91, 80, 55))  # Ajoute un nouveau joueur à la liste

#for numero, joueur in enumerate(titulaires, start=1):
 #   print(numero, ":", "Nom", joueur.nom, ":", joueur.note_generale(), "Note")  # Affiche le nom et la note générale de chaque joueur

#total_notes = 0
#for joueur in titulaires:
 #   total_notes += joueur.note_generale()  #« ajoute à total_notes la note de tout les joueur addiotioné ».

#force_equipe = total_notes / len(titulaires)  # Calcule la force de l'équipe en fonction des notes générales des joueurs

#print("Total des notes générales :", total_notes)
#print("Force de l'équipe :", force_equipe)

#print(len(titulaires))  # Affiche le nouveau nombre de joueurs dans la liste

#print(titulaires)  # Affiche la liste complète des joueurs


class Equipe:
    """Classe représentant une équipe de football."""
    def __init__(self, nom):
        """Initialiser les attributs de l'équipe."""
        self.nom = nom
        self.joueurs = []

    def ajouter_joueur(self, joueur):
        """Ajouter un joueur à l'équipe."""
        self.joueurs.append(joueur)
 
    def force_equipe(self):
        """Calculer la force de l'équipe en fonction des notes générales des joueurs."""

        if not self.joueurs:  # Vérifier si la liste des joueurs est vide
               return 0  # Éviter la division par zéro si l'équipe n'a pas de joueurs
        total_notes = 0  
        for joueur in self.joueurs:
            total_notes += joueur.note_generale()  
        return total_notes / len(self.joueurs)  


    def choisir_tireur(self): 
        """Determine qui choisir comme tireur."""
        joueur_chosi = [joueur for joueur in self.joueurs if joueur.peut_jouer()]  # Liste des joueurs pouvant jouer
        return random.choice(joueur_chosi)  # Retourner un joueur choisi au hasard parmi
        
    def en_dict(self):
        """Convertir les attributs de l'équipe en dictionnaire."""
        return {
            "nom": self.nom,
            "force_equipe": self.force_equipe(),
            "joueurs": [joueur.en_dict() for joueur in self.joueurs]
        }
       




class Match:
    """Classe représentant un match de football."""
    def __init__(self, equipe_a, equipe_b):
        """Initialiser les attributs du match."""
        self.equipe_a = equipe_a
        self.equipe_b = equipe_b
        self.score_a = 0
        self.score_b = 0


    def jouer(self):
        """simuler le déroulement du match et déterminer le score final."""
        for miniute in range(1,91):
               self.occasion(miniute, self.equipe_a)
               self.occasion(miniute, self.equipe_b)



    def  occasion(self,minute,equipe):
        """Simuler une occasion de but pour une équipe à une minute donnée."""
        if random.random() < 0.05:  # Probabilité de 5%
            tireur = equipe.choisir_tireur()
            if tireur.tirer():
                if equipe is self.equipe_a:
                    self.score_a += 1
                else:
                    self.score_b += 1
                print("But marqué par le joueur", tireur.nom, "de l'équipe", equipe.nom, "à la minute", minute)
              
            else:
                print("Tir raté par le joueur", tireur.nom, "de l'équipe", equipe.nom, "à la minute", minute)
            
    def resultat(self):
        """Afficher le résultat du match."""       
        if self.score_a > self.score_b:
            return self.equipe_a
        elif self.score_b > self.score_a:
            return self.equipe_b
        else:
            return None  # Retourner None pour indiquer un match nul
      
           
             




    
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




#comptage_buts = 0
#score = "0 - 0"  # Initialiser le score à 0 - 0
#for minute in range(1, 91):
   # print("Minute :", minute)
 #   if random.random() < 0.05:  # Probabilité de 5%  
   #     tireur = equipe_a.choisir_tireur()
   #     if tireur.tirer():
   #         comptage_buts += 1
      #      score = f"{comptage_buts} - 0" #f c'est pour formater le score en affichant le nombre de buts de l'équipe A et 0 pour l'équipe B
    #        print("But marqué par", tireur.nom, "à la minute", minute)
#print("Score actuel :", score)
        
            
   
#palmer = Joueur("Palmer", "Défenseur", 28, 1.85, False, 80, 10, 75, 90)

#tentative_tir = 0
#but_marque = False
#while not but_marque:
 #   if palmer.tirer():
      #  print("Palmer a marqué un but !")
      #  but_marque = True
   # else:
   #     print("Palmer a raté le tir.")
   # tentative_tir += 1
#print("Il a marqué au bout de :", tentative_tir, "tentatives.")



#match = Match(equipe_a, equipe_b)
#match.jouer()
#gagnant = match.resultat()
#print(f" Score : {match.equipe_a.nom} {match.score_a} - {match.score_b} {match.equipe_b.nom}")
#if gagnant:
 #   print(f" Le gagnant est : {gagnant.nom}")
#else:
  #  print(" Le match s'est terminé par un match nul")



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
