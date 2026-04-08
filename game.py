import random

def combat(equipe, monstre):
    print("Combat contre", monstre.nom)

    while monstre.pv > 0:
        for p in equipe:
            if p.pv > 0:
                degats = p.atk - monstre.defense
                if degats < 0:
                    degats = 0
                monstre.pv -= degats
                print(p.nom, "attaque", degats)

        if monstre.pv <= 0:
            print("Monstre mort")
            return True

        cible = random.choice(equipe)
        degats = monstre.atk - cible.defense
        if degats < 0:
            degats = 0

        cible.pv -= degats
        print(monstre.nom, "attaque", cible.nom)

        morts = 0
        for p in equipe:
            if p.pv <= 0:
                morts += 1

        if morts == len(equipe):
            print("Equipe morte")
            return False