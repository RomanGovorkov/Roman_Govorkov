import random

saajad = []
soovid = []

def kogu_soovid():
    try:
        n = int(input("Mitu soovi lisad? "))
        for i in range(n):
            s = input("Sisesta soov: ")
            soovid.append(s)
    except ValueError:
        print("Viga! Peab olema number.")

def kogu_saajad():
    try:
        n = int(input("Mitu saajat lisad? "))
        for i in range(n):
            mail = input("Sisesta email: ")
            if "@" in mail:
                saajad.append(mail)
            else:
                print("Vale email, peab olema @")
    except ValueError:
        print("Viga! Peab olema number.")