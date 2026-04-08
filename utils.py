from pymongo import MongoClient
from models import Personnage, Monstre
import random

client = MongoClient("mongodb://localhost:27017/")
db = client["jeu"]

def get_personnages():
    liste = []
    for p in db["personnages"].find():
        perso = Personnage(p["nom"], p["atk"], p["def"], p["pv"])
        liste.append(perso)
    return liste

def get_monstre():
    data = list(db["monstres"].find())
    m = random.choice(data)
    return Monstre(m["nom"], m["atk"], m["def"], m["pv"])