import random 
from equipe import Equipe


class Match:
    """Classe représentant un match de football."""
    def __init__(self, equipe_a: Equipe, equipe_b: Equipe) -> None:
        """Initialiser les attributs du match."""
        self.equipe_a = equipe_a
        self.equipe_b = equipe_b
        self.score_a = 0
        self.score_b = 0


    def jouer(self) -> None:
        """simuler le déroulement du match et déterminer le score final."""
        for miniute in range(1,91):
               self.occasion(miniute, self.equipe_a)
               self.occasion(miniute, self.equipe_b)



    def  occasion(self, minute: int, equipe:Equipe) -> None:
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
            
    def resultat(self) -> Equipe | None : 
        """Afficher le résultat du match."""       
        if self.score_a > self.score_b:
            return self.equipe_a
        elif self.score_b > self.score_a:
            return self.equipe_b
        else:
            return None  # Retourner None pour indiquer un match nul

