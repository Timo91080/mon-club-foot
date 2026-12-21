import random 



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

    def __init__(self, nom: str, poste: str, age: int, taille: float, blesse: bool, vitesse: int, tir: int, passe: int, defense: int) -> None:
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

    def tirer(self) -> bool:
        """Determiner si le joueur marque ou non."""
        return random.random() < (self.tir / 100)  # Probabilité de marquer en fonction de la statistique de tir


    def note_generale(self) -> float:
         """Calculer la note générale du joueur en fonction de ses statistiques."""
         return (self.vitesse + self.tir + self.passe + self.defense) / 4
        

    def peut_jouer(self) -> bool:
        """Determiner si le joueur peut jouer en fonction de son état de blessure."""
        return not self.blesse # si 


    def niveau_joueur(self) -> str:
        """Déterminer le niveau du joueur en fonction de sa note générale."""
        note = self.note_generale()
        if note >= 85:
           return "Star"
        elif note >= 78:
           return "Titulaire"
        else:
           return "Remplaçant"


    def en_dict(self)-> dict :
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



#numero correpo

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



