from fastapi import FastAPI
from donnees import equipe_a


app = FastAPI()    




@app.get("/")
def acceuil()-> dict:
    return {}


@app.get("/psg")
def lire_equipe() -> dict :
    return equipe_a.en_dict()

@app.get("/joueurs/{numero}")
def lire_numero(numero : int) -> dict:
    return equipe_a.joueurs[numero].en_dict() 