# Program na kreslení obrazců z hvězdiček

def obdelnik(a, b, plny):
    if a <= 0 or b <= 0:
        return None
    i = 1
    while i <= a:
        if plny or i == 1 or i == a or b == 1:
            print("*" * b)                    
        else:
            print("*" + " " * (b - 2) + "*")  
        i = i + 1



def ctverec(a, plny):
    return obdelnik(a, a, plny)


def trojuhelnik_levy(a):
    if a <= 0:
        return None
    i = 1
    while i <= a:
        print("*" * i)                 
        i = i + 1


def trojuhelnik_pravy(a):
    if a <= 0:
        return None
    i = 1
    while i <= a:
        print(" " * (a - i) + "*" * i)  # mezery + hvězdičky
        i = i + 1


def trojuhelnik_rovnoramenny(a):
    if a <= 0:
        return None
    if a % 2 == 1:      
        h = 1
    else:               
        h = 2
    while h <= a:
        print(" " * ((a - h) // 2) + "*" * h)
        h = h + 2      



print("VÍTEJ V PROGRAMU PRO KRESLENÍ GEOMETRICKÝCH TVARŮ")

odpoved = "ano"
while odpoved == "ano":
    tvar = input("Jaký obrazec chceš vykreslit? ")
    vysledek = True

    if tvar == "c" or tvar == "cn":
        a = int(input("Jak velká má být jeho strana? "))
        vysledek = ctverec(a, tvar == "c")     
    elif tvar == "o" or tvar == "on":
        a = int(input("Zadej stranu a: "))
        b = int(input("Zadej stranu b: "))
        vysledek = obdelnik(a, b, tvar == "o")
    elif tvar == "tpl" or tvar == "tp":
        vysledek = trojuhelnik_levy(int(input("Jak vysoký má být? ")))
    elif tvar == "tpp":
        vysledek = trojuhelnik_pravy(int(input("Jak vysoký má být? ")))
    elif tvar == "tr":
        vysledek = trojuhelnik_rovnoramenny(int(input("Jak dlouhá má být základna? ")))
    else:
        print("Takový obrazec neznám.")

    if vysledek is None:    
        print("Číslo musí být větší než nula.")

    odpoved = input("Chceš vykreslit další obrazec? ")

print("DĚKUJI ZA POUŽITÍ PROGRAMU")