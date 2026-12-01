while True:
    print("\n--- TEE VALIK ---")
    print("1. 15 arvu - mitu on täisarvud")
    print("2. Naturaalarvude summa (1 kuni A)")
    print("3. 8 arvu - positiivsete korrutis")
    print("4. Arvude ruudud (10 kuni 20)")
    print("5. Negatiivsete arvude summa (N arvu)")
    print("6. Negatiivsete, positiivsete ja nullide arv")
    print("7. Arvud vahemikus [A, B], mis jaguvad K-ga")
    print("8. Naturaalarvud 100-1000, mis jaguvad 7-ga (13.)")
    print("9. Arvude 100-200 summa, mis jaguvad 17-ga (22.)")
    print("10. Maatriks diagonaaliga 1-9 (16.)")
    print("11. Arvud kuni N, mis ei jagu 2, 3 ega 5-ga (25.)")
    print("12. SpongeBob praeb kotlette 🍔")
    print("0. Välju")

    valik = input("Vali tegevus: ")

    if valik == "0":
        print("Programm lõpetatud.")
        break

    elif valik == "1":
        tais_arvud = 0
        for i in range(15):
            try:
                arv = float(input(f"{i+1}. arv: "))
                if arv.is_integer():
                    tais_arvud += 1
            except ValueError:
                print("Palun sisestage arv.")
        print(f"Täisarve oli kokku: {tais_arvud}")

    elif valik == "2":
        try:
            A = int(input("Sisesta arv A: "))
            summa = 0
            for i in range(1, A + 1):
                summa += i
            print(f"Summa vahemikus 1 kuni {A} on {summa}.")
        except ValueError:
            print("Palun sisestage täisarv.")

    elif valik == "3":
        korrutis = 1
        for i in range(8):
            try:
                arv = float(input(f"{i + 1}. arv: "))
                if arv > 0:
                    korrutis *= arv
            except ValueError:
                print("Palun sisestage arv.")
        print(f"Positiivsete arvude korrutis on {korrutis}.")

    elif valik == "4":
        for i in range(10, 21):
            print(f"{i}^2 = {i**2}")

    elif valik == "5":
        try:
            N = int(input("N: "))
            summa = 0
            i = 0
            while i < N:
                arv = int(input("Sisesta arv: "))
                if arv < 0:
                    summa += arv
                i += 1
            print("Negatiivsete arvude summa:", summa)
        except ValueError:
            print("Palun sisestage täisarv.")

    elif valik == "6":
        try:
            N = int(input("Sisesta arvude kogus N: "))
            negatiivsed = 0
            positiivsed = 0
            nullid = 0
            for i in range(N):
                try:
                    arv = float(input(f"{i+1}. arv: "))
                    if arv < 0:
                        negatiivsed += 1
                    elif arv > 0:
                        positiivsed += 1
                    else:
                        nullid += 1
                except ValueError:
                    print("Palun sisestage arv.")
            print(f"Negatiivsete arvude arv: {negatiivsed}")
            print(f"Positiivsete arvude arv: {positiivsed}")
            print(f"Nullide arv: {nullid}")
        except ValueError:
            print("Palun sisestage täisarv.")

    elif valik == "7":
        try:
            A = int(input("Sisesta vahemiku algus (A): "))
            B = int(input("Sisesta vahemiku lõpp (B): "))
            K = int(input("Sisesta jagaja (K): "))
            for i in range(A, B + 1):
                if i % K == 0:
                    print(i)
        except ValueError:
            print("Palun sisestage täisarvud.")

    elif valik == "8":
        kogus = 0
        summa = 0
        for i in range(100, 1001):
            if i % 7 == 0:
                print(i)
                kogus += 1
                summa += i
        print("7-ga jaguvate arvude arv:", kogus)
        print("Nende arvude summa:", summa)

    elif valik == "9":
        kogus = 0
        summa = 0
        for i in range(100, 201):
            if i % 17 == 0:
                print(i)
                kogus += 1
                summa += i
        print("17-ga jaguvate arvude arv:", kogus)
        print("17-ga jaguvate arvude summa:", summa)

    elif valik == "10":
        for rida in range(1, 10):
            for veerg in range(1, 10):
                if rida == veerg:
                    print(rida, end=" ")
                else:
                    print(0, end=" ")
            print()

    elif valik == "11":
        try:
            n = int(input("Sisesta naturaalarv N: "))
            kogus = 0
            for i in range(1, n + 1):
                if not (i % 2 == 0 or i % 3 == 0 or i % 5 == 0):
                    kogus += 1
            print("Sobivate arvude kogus:", kogus)
        except ValueError:
            print("Palun sisestage täisarv.")

    elif valik == "12":
        try:
            K = int(input("Mitu kotletti on (K): "))
            M = int(input("Mitu kotletti mahub pannile (M): "))
            tais_pannid = K // M
            jaak = K % M
            print(f"Täis pannitäisi: {tais_pannid}")
            print(f"Viimasele pannile jääb: {jaak}")
        except ValueError:
            print("Palun sisestage täisarvud.")

    else:
        print("Vale valik!")


