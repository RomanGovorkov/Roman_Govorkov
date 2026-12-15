# PYTHON · PEATÜKK 5
# Kasutaja funktsioonid

from Minu_Oma_Moodul import *


#Funktsioon tervita()
kasutaja=input("Sisesta oma nimi: ")
tervita(kasutaja)
tervita("Kiruha")

print(korruta(5, 10))
korrutis=korruta(3, 4)
print(korrutis)

arv1=float(input("Sisesta esimene arv: "))
arv2=float(input("Sisesta teine arv: "))
print(korruta(arv1, arv2))

l=float(input("Laius: "))
k=float(input("Kõrgus: "))
S, P = nelinurk(l, k)
print(f"Nelinuurga pindala on: {S}")
print(f"Nelinuurga perimeeter on: {P}")

#Funktsioon tervita_keelega()
nimi=input("Sisesta oma nimi: ")
tervita_keelega(nimi)

keel=input("Sisesta oma eelistatud keel (et/en/ru): ")
tervita_keelega(nimi, keel)

#Funktsioon arvuta_käibemaks()
while True:
    try:
        hind = float(input("Sisesta toote hind ilma käibemaksuta: "))
        if hind < 0:
            print("Hind ei saa olla negatiivne. Proovi uuesti")
            continue
        break
    except ValueError:
        print("Palun sisesta kehtiv arv.")

käibemaks = arvuta_käibemaks(hind)
print(f"Tooote käibemaks on: {käibemaks}")



#rekursiivsed funktsioonid faktoriaal() ja loenda()
N=faktoriaal(6)
print(N)

print(loenda(10))


#7. Ring
#Kirjuta funktsioon circle, mis võtab ühe argumendi – ringiraadiuse – ja tagastab kaks väärtust: ringi ümbermõõdu ja pindala,
# mõlemad kahe komakohaga. Kasuta math.pi.


print(circle(3))  


#5. Suurim ja väikseim

# Kirjuta funktsioon min_max, mis võtab argumendiks arvude loendi ja tagastab kaks arvu:
# kõigepealt väikseima, siis suurima. Vihje: min(numbers), max(numbers).
#Näide:min_max([5, -2, 9])   →  (-2, 9)

print(min_max([4, 9, 1, 7, 2])) 

#14. Faktoriaal
#Kirjuta funktsioon factorial, mis võtab ühe argumendi n ja tagastab arvu n faktoriaali (1 · 2 · 3 · … · n).
# Kasuta tsüklit, mitte math.factorial(). 0 faktoriaal on 1.

factorial(5)
factorial(0)

#18. Hinne punktidest
#Kirjuta funktsioon grade, mis võtab argumendiks punktid (0–100) ja tagastab hinde: 90 ja rohkem → 5,
# 75 ja rohkem → 4, 50 ja rohkem → 3, muidu 2. Kui punktid ei ole vahemikus 0–100, tagasta "Vigased punktid".

print(grade(82))   
print(grade(120))  

#2. Ruut
#Kirjuta funktsioon square, mis võtab ühe argumendi – ruudu külje pikkuse.
# Funktsioon tagastab kolm väärtust: ruudu ümbermõõdu, pindala ja diagonaali.

print(square(5)) 





from math import pi
import math

def tervita(nimi: str):
    """
    Funktsioon tervitab kasutajat nime järgi.
    nimi: str, kasutaja nimi
    """
    print(f"Tere, {nimi}!")

def korruta(a: float, b: float) -> float:
    """
    Funktsioon korrutab kaks arvu.
    a: float, esimene arv
    b: float, teine arv
    """
    return a * b

def nelinurk(laius: float, kõrgus: float) -> float:
    """

    Fumktsioon arvutab nelinurga Sja P
    laius: float, nelinurga laius
    kõrgus: float, nelunurga kõrgus
    """
    if laius>0 and kõrgus>0:
        S = laius * kõrgus
        P = 2*(laius + kõrgus)

    else:
        S = 0
        P = 0
    return S, P

def tervita_keelega(nimi: str, keel: str = "et"):
    """
    Funktsioon tervitab kasutajat nime ja keele järgi.
    nimi: str, kasutaja nimi
    keel: str, kasutaja eelistatud keel, vaikimisi "et" (eesti keel)
    """
    if keel == "et":
        print(f"Tere, {nimi}!")
    elif keel == "en":
        print(f"Hello, {nimi}!")
    elif keel == "ru":
        print(f"Привет, {nimi}!")
    else:
        print(f"Tere, {nimi}! (keel pole toetatud)")

#global muutuja/konstant
#PI = 3.14159
KAIBEMAKS=0.24
def arvuta_käibemaks(hind: float) -> float:
    """
    Funktsioon arvutab käibemaksu antud hinna põhjal
    hind: float, toote hind ilma käibemaksuta
    """
    return round(hind * KAIBEMAKS, 2)

#rekursiivne funktsioon
# 5!=5*4*3*2*1=120
def faktoriaal(n: int) -> int:
    """
    Funktsioon arvutab antud arvu faktoriaali.
    n: int, arv mille faktoriaali arvutame
    """
    if n ==0:
        return 1
    else:
        return n * faktoriaal(n-1)



def loenda(n: int):
    """
    funktsioon loendab n kuni 0.
    n: int, arv kuni milleni loendada
    """
    if n==0:
        print("Start")
        return
    print(n)
    loenda(n-1)

#7.
def circle(r: float):
    """Tagastab ringi ümbermõõdu ja pindala kahe komakohaga."""
    umbermoot = round(2 * math.pi * r, 2)
    pindala = round(math.pi * r ** 2, 2)
    return umbermoot, pindala


#5.
def min_max(numbers: list):
    return min(numbers), max(numbers)

#14.
def factorial(n: int):
    tulemus = 1
    for i in range(1, n + 1):
        tulemus *=i 
    return tulemus


#18.
def grade(punktid: int):
    if punktid < 0 or punktid > 100:
        return
    elif punktid >= 90:
        return 5
    elif punktid >= 75:
        return 4
    elif punktid >= 50:
        return 3
    else :
        return 2

#2.
def square(a: float):
    umbermoot = 4 * a
    pindala = a ** 2
    diagonaal = round(math.sqrt(2) * a, 2)
    return umbermoot, pindala, diagonaal