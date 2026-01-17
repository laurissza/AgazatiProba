class Adatok:
    def __init__(self, sor):
        adatok=sor.strip().split(':')
        self.kategoria=str(adatok[0])
        self.szoveg=adatok[1]
        self.pontszam=int(adatok[2])