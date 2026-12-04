class Czujnik:
    def __init__(self, nazwa):
        self.nazwa = nazwa
        self.jednostka = "C"
        self.pomiary = []

a = Czujnik("A")
a.jednostka = "K"   # przy literówce python nie zgłasza błedów, tylko tworzy nowy atrybut obiektu
a.pomiary.append(25.0)

print(a.jednostka)
print(a.pomiary)
print(vars(a))

######################################################

class Czujnik:
    pomiary = []

    def __init__(self, nazwa):
        self.nazwa = nazwa

a = Czujnik("A")
b = Czujnik("B")
a.pomiary.append(21.5)

print(b.pomiary)     # atrybut klasy jest wspólny dla wszystkich obiektów

#####################################################

print("ZADANIE 1")

class Konto:
    def __init__(self, wlasciciel, saldo=0):
        self.wlasciciel = wlasciciel
        self.saldo = saldo

    def wplac(self, kwota):
        self.saldo += kwota

    def wyplac(self, kwota):
        if self.saldo < kwota:
            return False
        self.saldo -= kwota
        return True

konto1 = Konto("Jan")
konto1.wplac(100)

konto2 = Konto("Karol")
konto2.wplac(200)
konto2.wyplac(300)
konto2.wyplac(50)

print(konto1.saldo)
print(konto2.saldo)

######################################################
print("ZADANIE 2")

class Czujnik:
    def __init__(self, nazwa, jednostka="C"):
        self.nazwa = nazwa
        self.jednostka = jednostka
        self.pomiary = []

    def dodaj_pomiar(self, pomiar):
        self.pomiary.append(pomiar)

    def srednia(self):
        if not self.pomiary:
            return None
        return sum(self.pomiary) / len(self.pomiary)

    def minimum(self):
        if not self.pomiary:
            return None
        return min(self.pomiary)

    def maksimum(self):
        if not self.pomiary:
            return None
        return max(self.pomiary)

    def poza_zakresem(self, lo, hi):
        return [p for p in self.pomiary if not (lo <= p <= hi)]

a = Czujnik("A")
a.dodaj_pomiar(25.0)
a.dodaj_pomiar(30.0)
b = Czujnik("B")
b.dodaj_pomiar(20.0)
b.dodaj_pomiar(35.0)

czujniki = [a, b]

print(f'Najcieplejszy czujnik: {max(czujniki, key=lambda x: x.maksimum()).nazwa}: {max(czujniki, key=lambda x: x.maksimum()).pomiary}')