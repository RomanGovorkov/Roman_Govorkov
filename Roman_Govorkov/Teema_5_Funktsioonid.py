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
