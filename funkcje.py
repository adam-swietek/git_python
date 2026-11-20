def minmax(*pomiary):
    if pomiary:
        return (min(pomiary), max(pomiary))
    else:
        raise ValueError("brak pomiarów")

dane = [3, 9, 4]

#print(minmax(8, 12, 10))
#print(minmax(*dane))

def przetworz(*pomiary, minimum=None, maksimum=None, skala=1):
    output = []
    
    for p in pomiary:
        if minimum is not None and p < minimum:
            continue
        if maksimum is not None and p > maksimum:
            continue
        output.append(p*skala)
    return output

#print(przetworz(3, 9, 4, skala=2))

def ostatnia_litera(s):
    return s[-1]

dane = [-7, 3, -2, 10, 5]
slowa = ['kot', 'Ala', 'pies', 'ma']

#print(sorted(dane, key=abs))
#print(max(slowa, key=len))
#print(sorted(slowa, key=ostatnia_litera))


wyniki = [("Nowak", 21), ("Kowal", 19), ("Adamek", 21)]

ranking = sorted(wyniki, key=lambda w: (-w[1], w[0]))

#print(ranking)

def na_f(c):
    return c * 9 / 5 + 32

celcjusz = [20, 25, 30]

wynik = map(na_f, celcjusz)

#print(list(wynik))

def poprawny(p):
    return 0 <= p <= 20

pomiary = [4, 9, 15, 22, -1]

#print(list(filter(poprawny, pomiary)))
#print(list(filter(lambda p: p%2 == 0, pomiary)))

slowa = ["python", "git", "lambda", "map", "filter"]

#print(list(map(str.upper, slowa)))
#print(list(filter(lambda s: len(s) > 3, slowa)))
#print([s.upper() for s in slowa if len(s) > 3])

funkcje = []
for n in [1, 2, 3]:
    funkcje.append(lambda x: x * n)

#print([f(10) for f in funkcje])

def filtruj_i_zmien(dane, filtry=(), transformacje=()):
    wynik = []
    for d in dane:
        if all(f(d) for f in filtry):
            for t in transformacje:
                d = t(d)
            wynik.append(d)
    return wynik

def w_zakresie(lo, hi):
    return lambda x: lo <= x <= hi

def skaluj(k):
    return lambda x: x * k

dane = [4, 9, 15, 22]

zakres = [w_zakresie(5, 20)]

print(filtruj_i_zmien(dane, zakres))
print(filtruj_i_zmien(dane, zakres, [skaluj(10), lambda x: x + 1]))