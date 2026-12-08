# Tase 1 · Lihtsad ülesanded
# Üks loend ja tavalised loendi funktsioonid.

# 1. Kordustega nimed 🔁
# Antud on loend, kus nimed korduvad. Koosta programm, mis väljastab nimed ilma kordusteta.


nimi = ["Kiruha", "Roman", "Sonja", "Oleg", "Roman", "Oleg", "Oleg", "Kiruha", "Kiruha"]
unikaalsed = []
for n in nimi:
    if n not in unikaalsed:
        unikaalsed.append(n)
print(unikaalsed)

# 2. Vanused 🎂

# Koosta vanuste loend ja leia:

# suurim vanus,
# väikseim vanus,
# kogusumma,
# keskmine.

vanused = [16, 17, 15, 18, 20, 16]

suurim = max(vanused)
vaikseim = min(vanused)
kogusumma = sum(vanused)
keskmine = len(vanused)

print("Suurim vanus:", suurim)
print("Väikseim vanus:", vaikseim)
print("Kogusumma:", kogusumma)
print("Keskmine:", keskmine, )
                         
# 3. Kasuta loendis olevaid arve ja joonista tärnidest diagramm. Näiteks loendi [18, 19, 32, 41, 52, 12] korral:

# ******************
# *******************
# ********************************
# *****************************************
# ****************************************************
# ************


arvud = [18, 19, 32, 41, 52, 12]

for arv in arvud:
    print("*" * arv)


#  4. „Arvud“ 🤷‍♂️

# Leia loendi suurim arv, jaga see loendi pikkusega ja pane tulemus suurima arvu asemele.

arvud = [10, 25, 5, 40, 15]

suurim = max(arvud)
indeks = arvud.index(suurim)
arvud[indeks] = suurim / len(arvud)

print(arvud)

#  6. Jah/Ei vastus 🎱

# Koosta loend vastustega: „Jah, kindlasti!“, „Jah!“, „Võib-olla!“, „Ei!“.
# Programm annab kasutaja küsimusele juhusliku vastuse. 
import random

vastused = ["Jah, kindlasti!", "Jah!", "Võib-olla!", "Ei!"]

kusimus = input("Esita oma küsimus: ")
print(random.choice(vastused))

