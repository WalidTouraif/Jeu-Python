from utils import get_personnages, get_monstre
from game import combat

def main():
    print("1. Jouer")
    print("2. Quitter")

    choix = input("Choix: ")

    if choix == "1":
        equipe = []

        persos = get_personnages()

        for i in range(3):
            print("Choisis perso:")
            for j in range(len(persos)):
                print(j, persos[j].nom)

            x = int(input())
            equipe.append(persos[x])

        score = 0

        while True:
            monstre = get_monstre()
            win = combat(equipe, monstre)

            if win:
                score += 1
                print("Score:", score)
            else:
                print("Perdu")
                break

    else:
        print("Fin")

main()