# 1. Ostunimekiri
# Loo list ['piim', 'leib', 'või']. Lisa lõppu juust, algusesse munad, eemalda või. 
# Sorteeri tähestiku järgi ja väljasta iga toode eraldi real numbriga.
from multiprocessing import Value


ostud = ['piim', 'leib', 'või']
# Kirjuta oma kood siia
tooted=["piim", "leib", "või"]

print("Algne nimekiri:\n", tooted)
tooted.append("juust")
print("Nimekiri pärast juustu lisamist:\n", tooted)
tooted.insert(0, "munad")
print("Nimeriki pärast munade lisamist:\n", tooted)
tooted. remove("või")   
print("Nimeriki pärast või eemaldamist:\n", tooted)
tooted.sort()
print("Nimeriki pärast sorteerimist:\n", tooted)
for i, toode in enumerate(tooted, 1):
    print(f"{i}. {toode}")



# 2. Hinded
# Antud on hinnete list. Väljasta hinnete arv, keskmine (kaks komakohta), parim ja halvim hinne ning mitu viit on.
hinnad = [4, 5, 3, 5, 2, 4, 5]
print("Hunnad on:", hinnad)
print("Hinnate arv:", len(hinnad))
keskmine = sum(hinnad) / len(hinnad)
print("Keskmine hinne: {:.2f}".format(keskmine))
print("Parim hinne:", max(hinnad))
print("Halvim hinne:", min(hinnad))
print("Viite on:", hinnad.count(5))

# 3. Nädalapäev
# Salvesta nädalapäevade nimed listi. 
# Küsi number 1–7 ja väljasta vastav päev ilma if…elif-ahelata, kasutades indeksit. 
# Kontrolli, et number oleks õiges vahemikus.
nadalapaevad = [
    "esmaspäev",
    "teisipäev",
    "kolmapäev",
    "neljapäev",
    "reede",
    "laupäev",
    "pühapäev"
]

while True:
    try:
        number = int(input("Sisesta number 1-7: "))
        if 1 <= number <= 7:
            break
        else:
            print("Palun sisesta number vahemikus 1-7.")
    except ValueError:
        print("See ei ole täisarv.")

print(f"{number}. päev on {nadalapaevad[number - 1]}")



#4. Viis arvu
#Küsi kasutajalt 5 arvu ja salvesta need listi. 
#Väljasta list sisestamise järjekorras, tagurpidi ja kasvavalt sorteerituna.
# print("Siselda 5 arvu")
# for i in range(5):
#     while True:
#     try:
#         arvud = float(input(f"Sisesta {i + 1}. arv: "))
#         arvud.append(arv)
#         break
#     except ValueError:
#         print("See ei ole arv.")
# print("Sisestatud arvud:", arvud)
# print("Arvud tagurpidi:", arvud[::-1]) # tagurpidi arvud.reverse()
# print("Arvud kasvavalt sorteerituna:", sorted(arvud))
# print("Arvud kahenevalt sorteerituna:", sorted(arvud, reverse=True))


#5. Paaris ja paaritu
#Loo 10 juhusliku arvuga list (1–100). 
#Jaga arvud kahte uude listi: paarisarvud ja paaritud arvud. 
#Väljasta mõlemad listid ja nende pikkused.
from random import *
arvud = []
for i in range(10):
    arvud.append(randint(1, 100))
print("Juhuslikud arvud:", arvud)

paarisarvud = []
paaritud_arvud = []

for arv in arvud:
    if arv % 2 == 0:
        paarisarvud.append(arv)
    else:
        paaritud_arvud.append(arv)

print("Paarisarvud:\n", paarisarvud, "kokku:", len(paarisarvud))
print("Paaritud arvud:\n", paaritud_arvud, "kokku:", len(paaritud_arvud))