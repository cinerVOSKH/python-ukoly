# Program: Senzor teploty 

def prumerna_teplota(teploty):
    soucet = 0
    for t in teploty:
        soucet = soucet + t
    prumer = soucet / len(teploty)
    return prumer

def nejnizsi_teplota(teploty):
    nejmensi = teploty[0]
    for t in teploty:
        if t < nejmensi:
            nejmensi = t
    return nejmensi


def pocet_podprumernych(teploty, prumer):
    pocet = 0
    for t in teploty:
        if t < prumer:
            pocet = pocet + 1
    return pocet

# hlavní program
print("Zadej prosím 7 denních teplot:")
teploty = []

for i in range(7):
    zadani = float(input(f"Teplota pro den {i + 1}: "))
    teploty.append(zadani)

prumer = prumerna_teplota(teploty)
nejnizsi = nejnizsi_teplota(teploty)
podprumerne = pocet_podprumernych(teploty, prumer)


print("\n--- VÝSLEDKY ---")
print("Zadané teploty:", teploty)
print("Průměrná teplota:", round(prumer, 2), "°C")
print("Nejnižší teplota:", nejnizsi, "°C")
print("Počet dnů, kdy byla teplota pod průměrem:", podprumerne)