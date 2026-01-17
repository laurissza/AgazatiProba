from fajlosztaly import Adatok
print("III.")
lista = []

try:
    with open ("teszt_adatok.txt", "r", encoding="utf-8") as f:
        fejlec=f.readline()
        for sor in f:
            if sor.split():
                lista.append(Adatok(sor))

except FileNotFoundError:
    print("A file nem található!")

def Alap_atlag(lista):

    #atlag=összeg/darab

    pont_osszeg=0
    alap_db=0

    for szam in lista:
        if szam.kategoria == "Alap":
            pont_osszeg+=szam.pontszam
            alap_db+=1
    

    if alap_db>0:
        atlag=pont_osszeg/alap_db
    print(f"Az alapszintű feladatok átlagpontszáma: {atlag:.1f}")

Alap_atlag(lista)