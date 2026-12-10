def vynasob_dvema(seznam):
    i = 0
    while i < len(seznam):
        seznam[i] = seznam[i] * 2
        i += 1
    return seznam

# Vzorové vstupní hodnoty a příklad použití
cisla = [1, 5, 8, 12]

vysledek = vynasob_dvema(cisla)
print(f"Upravený seznam: {vysledek}")