import random 
from joueur import Joueur




class Equipe:
    """Classe représentant une équipe de football."""
    def __init__(self, nom:str ) -> None :
        """Initialiser les attributs de l'équipe."""
        self.nom = nom
        self.joueurs: list[Joueur] = []

    def ajouter_joueur(self, joueur: Joueur) -> None:
        """Ajouter un joueur à l'équipe."""
        self.joueurs.append(joueur)
 
    def force_equipe(self) -> float:
        """Calculer la force de l'équipe en fonction des notes générales des joueurs."""

        if not self.joueurs:  # Vérifier si la liste des joueurs est vide
               return 0  # Éviter la division par zéro si l'équipe n'a pas de joueurs
        total_notes = 0  
        for joueur in self.joueurs:
            total_notes += joueur.note_generale()      
        return total_notes / len(self.joueurs)  


    def choisir_tireur(self) -> Joueur : 
        """Determine qui choisir comme tireur."""
        joueur_chosi = [joueur for joueur in self.joueurs if joueur.peut_jouer()]  # Liste des joueurs pouvant jouer
        return random.choice(joueur_chosi)  # Retourner un joueur choisi au hasard parmi
        
    def en_dict(self) -> dict:
        """Convertir les attributs de l'équipe en dictionnaire."""
        return {
            "nom": self.nom,
            "force_equipe": self.force_equipe(),
            "joueurs": [joueur.en_dict() for joueur in self.joueurs]
        }


if __name__ == "__main__": # veut dire que le code qui suit ne sera exécuté que si le fichier est exécuté directement, et non importé comme module dans un autre fichier.
    print("Test du staff")
       





    
