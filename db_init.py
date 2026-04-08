from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["jeu"]

personnages = db["personnages"]
monstres = db["monstres"]

personnages.delete_many({})
monstres.delete_many({})

liste_perso = [
    {"nom": "Guerrier", "atk": 15, "def": 10, "pv": 100},
    {"nom": "Mage", "atk": 20, "def": 5, "pv": 80},
    {"nom": "Archer", "atk": 18, "def": 7, "pv": 90}
]

liste_monstres = [
    {"nom": "Gobelin", "atk": 10, "def": 5, "pv": 50},
    {"nom": "Orc", "atk": 20, "def": 8, "pv": 120}
]

personnages.insert_many(liste_perso)
monstres.insert_many(liste_monstres)

print("Base remplie")