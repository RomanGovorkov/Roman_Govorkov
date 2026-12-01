# Parandasin valed jutumärgid lõpus
print("*** Arvu numbrid ***")
print()

while True:
    try:
        # Puudus üks sulg lõpus
        arv = abs(int(input("Sisesta täisarv => ")))
        break
    except ValueError:
        print("See ei ole täisarv")

# Oli üks =, panin kaks ==
if arv == 0:
    print("Nulliga pole mõtet midagi teha")
else:
    kogus = 0
    # Oli kaks ==, panin ühe =
    summa = 0
    b = arv
    while b > 0:
        number = b % 10
        # Oli =+, parandasin +=
        summa += number
        kogus += 1
        # Panin selle rea tsükli sisse ja ei olnud taande
        b = b // 10
        
    # Ei olnud koma pärast sõna kogus
        print("Arvus on", kogus, "numbrit")
        print("Numbrite summa:", summa)




     #Õige vastus

 # *** Arvu numbrid ***

# Sisesta täisarv => tere
# See ei ole täisarv
# Sisesta täisarv => 4.5
# See ei ole täisarv
# Sisesta täisarv => 2026
# Arvus on 4 numbrit
# Numbrite summa: 10
