from dataclasses import dataclass, field

print("###### WYKLAD 6 ######")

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

    def __repr__(self):
        return f"Konto({self.wlasciciel!r}, {self.saldo!r})"

    def __str__(self):
        return f"Konto {self.wlasciciel}: saldo = {self.saldo} zł"

    def __eq__(self, other):
        if not isinstance(other, Konto):
            return NotImplemented
        return self.wlasciciel == other.wlasciciel and self.saldo == other.saldo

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

    def opis(self):
        return f"{self.nazwa}: {self.srednia()} C"

a = Czujnik("A")
a.dodaj_pomiar(25.0)
a.dodaj_pomiar(30.0)
b = Czujnik("B")
b.dodaj_pomiar(20.0)
b.dodaj_pomiar(35.0)

czujniki = [a, b]

print(f'Najcieplejszy czujnik: {max(czujniki, key=lambda x: x.maksimum()).nazwa}: {max(czujniki, key=lambda x: x.maksimum()).pomiary}')

print("###### WYKLAD 7 ######")

class CzujnikTemperatury(Czujnik):
    pass

class CzujnikWilgotnosci(Czujnik):
    def dodaj_pomiar(self, wartosc):
        if 0 <= wartosc <= 100:
            self.pomiary.append(wartosc)

'''
t = CzujnikTemperatury("T1")
t.dodaj_pomiar(21.5)
print(t.opis())
print(isinstance(t, Czujnik))
'''

w = CzujnikWilgotnosci("W1", "%")
w.dodaj_pomiar(45)
w.dodaj_pomiar(130)
print(w.pomiary)
print(w.opis())

print("#### ZADANIE 1 #####")

class KontoOszczednosciowe(Konto):
    def __init__(self, wlasciciel, saldo=0, stopa=0.05):
        super().__init__(wlasciciel, saldo)
        self.stopa = stopa

    def nalicz_odsetki(self):
        self.saldo += self.saldo * self.stopa

k = KontoOszczednosciowe("Ola", 1000)
k.nalicz_odsetki()
print(k.saldo)

print("########################")

czujniki = [Czujnik("A"), CzujnikTemperatury("T1"), CzujnikWilgotnosci("W1")]
for c in czujniki:
    c.dodaj_pomiar(26)

class Kamera:
    def opis(self):
        return f"K1: obraz OK"

for c in czujniki + [Kamera()]:
    print(c.opis())

print("###### ZADANIE 2 ######")

@dataclass
class Czujnik:
    nazwa: str
    jednostka: str = "C"
    pomiary: list = field(default_factory=list)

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

    def opis(self):
        return f"{self.nazwa}: {self.srednia()} C"

    def __str__(self):
        return self.opis()

class CzujnikTemperatury(Czujnik):
    def __init__(self, nazwa, prog, jednostka="C"):
        super().__init__(nazwa, jednostka)
        self.prog = prog

    def alarm(self):
        return [p for p in self.pomiary if p > self.prog]

    def opis(self):
        return super().opis() + f" (prog: {self.prog})"

class CzujnikWilgotnosci(Czujnik):
    def __init__(self, nazwa, jednostka="%"):
        super().__init__(nazwa, jednostka)

    def dodaj_pomiar(self, wartosc):
        if 0 <= wartosc <= 100:
            super().dodaj_pomiar(wartosc)

class Stacja:
    def __init__(self, nazwa):
        self.czujniki = []
        self.nazwa = nazwa

    def dodaj_czujnik(self, czujnik):
        self.czujniki.append(czujnik)

    def raport(self):
        return [c.opis() for c in self.czujniki]

    def alarmy(self):
        return {c.nazwa: c.alarm() for c in self.czujniki if isinstance(c, CzujnikTemperatury)}

print("###### PRZYKLADOWE WYKONANIA ZADANIA 2 ######")

# Czujnik temperatury z progiem alarmowym
t1 = CzujnikTemperatury("T1", prog=28)
t1.dodaj_pomiar(25.0)
t1.dodaj_pomiar(30.0)
t1.dodaj_pomiar(29.5)

print(t1.opis())                    # opis z progiem (nadpisany w podklasie)
print("alarmy T1:", t1.alarm())     # pomiary powyżej progu 28
print("poza zakresem 26-29:", t1.poza_zakresem(26, 29))

# Czujnik wilgotnosci - odrzuca pomiary poza 0-100
w1 = CzujnikWilgotnosci("W1")
w1.dodaj_pomiar(45)
w1.dodaj_pomiar(130)                # odrzucony
w1.dodaj_pomiar(60)
print("pomiary W1:", w1.pomiary)    # tylko [45, 60]
print(w1.opis())

# Stacja zbiera czujniki i generuje raporty
stacja = Stacja("Stacja A")
stacja.dodaj_czujnik(t1)
stacja.dodaj_czujnik(w1)

print("raport:", stacja.raport())
print("alarmy stacji:", stacja.alarmy())

# Czujnik bez pomiarow
pusty = Czujnik("P")
print("srednia pustego:", pusty.srednia())   # None

print("###### WYKLAD 8 ######")

@dataclass(order=True, frozen=True)
class Pomiar:
    wartosc: float
    czujnik: str

a = Czujnik("A")
a.dodaj_pomiar(25.0)
a.dodaj_pomiar(23.0)

print(print(a))

dane = [Pomiar(25.0, "A"), Pomiar(23.0, "A"), Pomiar(30.0, "B"), Pomiar(28.0, "B")]
print(sorted(dane))