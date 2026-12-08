
# Ülesanne 1.1 Kordustega nimed 🔁
# Antud on loend, kus nimed korduvad. Koosta programm, mis väljastab nimed ilma kordusteta.


nimi = ["Kiruha", "Roman", "Sonja", "Oleg", "Roman", "Oleg", "Oleg", "Kiruha", "Kiruha"]
unikaalsed = []
for n in nimi:
    if n not in unikaalsed:
        unikaalsed.append(n)
print(unikaalsed)

                         
# Ülesanne 1.3 Kasuta loendis olevaid arve ja joonista tärnidest diagramm. Näiteks loendi [18, 19, 32, 41, 52, 12] korral:

# ******************
# *******************
# ********************************
# *****************************************
# ****************************************************
# ************


arvud = [18, 19, 32, 41, 52, 12]

for arv in arvud:
    print("*" * arv)


# Ülesanne 1.4 „Arvud“ 🤷‍♂️

# Leia loendi suurim arv, jaga see loendi pikkusega ja pane tulemus suurima arvu asemele.

arvud = [10, 25, 5, 40, 15]

suurim = max(arvud)
indeks = arvud.index(suurim)
arvud[indeks] = suurim / len(arvud)

print(arvud)

# Ülesanne 1.6 Jah/Ei vastus 🎱

# Koosta loend vastustega: „Jah, kindlasti!“, „Jah!“, „Võib-olla!“, „Ei!“.
# Programm annab kasutaja küsimusele juhusliku vastuse. 
import random

vastused = ["Jah, kindlasti!", "Jah!", "Võib-olla!", "Ei!"]

kusimus = input("Esita oma küsimus: ")
print(random.choice(vastused))



# Ülesanne 2.12  Min ja max vahetamine 🔄
# Genereeri 10 juhuslikku arvu. Vaheta loendis väikseim ja suurim arv omavahel.
import random

arvud = [random.randint(1, 100) for _ in range(10)]
print("Enne:", arvud)

min_i = arvud.index(min(arvud))
max_i = arvud.index(max(arvud))

arvud[min_i], arvud[max_i] = arvud[max_i], arvud[min_i]

print("Pärast:", arvud)