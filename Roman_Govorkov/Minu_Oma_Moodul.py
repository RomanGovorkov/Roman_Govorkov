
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

def tervita_keelega(nimi: str, keel: str):
    """
    Funktsioon tervitab kasutajat nime ja keelse järgi.
    numu: srt, kasutaja nimi
    keel: str, kasutaja eelistatud keel, vaikumisi "et" (eestikeel)
    """
    if keel ==" et":
        print(f"Tere, {nimi}!")
    elif keel == "en":
        print(f"Hello, {nimi}")
    elif keel == "ru":
        print(f"Привет, {nimi}")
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
