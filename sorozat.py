import random

veletlen_szamok = []

def eredmenyek():

    for szam in range(7):
        veletlen_szamok.append(random.randint(-2, 5))

    print("II/A, B:")
    print(*veletlen_szamok, sep=';')

eredmenyek()

def sikertelen(veletlen_szamok):
    paratlan_db=0

    for szam in veletlen_szamok:
        if szam%2==1:
            paratlan_db+=1
    return paratlan_db

eredmeny=sikertelen(veletlen_szamok)

print(f"II/C, D: \n A sikertelen próbálkozások: {eredmeny}")

sikertelen(veletlen_szamok)

