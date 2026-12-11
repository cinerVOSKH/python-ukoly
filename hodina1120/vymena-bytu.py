# Výpočet celkové výměry bytu v m2

def obsah_obdelnik(a,b):         # funkce pro výpočet výměry pokoje
    if a <= 0 or b <= 0:
        return None
    obsah = a * b
    return obsah                 # return a * b

print(" **** Program pro celkovou výměru bytu ****")
pocet_pokuju = int(input("Zadej počet pokojů: "))

pokoj = 1
celkova_vymera = 0
while pokoj <= pocet_pokuju:
    print(f"Zadej rozměry {pokoj}. pokoje: ")
    strana_a = float(input("Zadej délku strany a (m): "))
    strana_b = float(input("Zadej délku strany b (m): "))
    rozloha_pokoje = obsah_obdelnik(strana_a, strana_b)
    if rozloha_pokoje != None:
        celkova_vymera += rozloha_pokoje
        pokoj += 1
    else:
        print("Zadané rozměry musí být kladné číslo. Zadej je znovu.")
if (pocet_pokuju > 0):
    print(f"Celková výměra bytu je: {celkova_vymera} m2")
else:
    print("Počet pokojů musí být kladné číslo.")