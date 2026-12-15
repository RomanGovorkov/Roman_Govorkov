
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