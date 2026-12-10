def prvni_vetsi_nez(cisla, prah):
    i = 0
    while i < len(cisla):
        if cisla[i] > prah:
            return cisla[i]
        elif cisla[i] <= prah:
            i += 1
    return None

# Vzorové vstupní hodnoty a příklad použití
hodnoty = [3, 8, 12, 5, 20]
limit = 10

vysledek = prvni_vetsi_nez(hodnoty, limit)
print(f"První prvek větší než {limit} je: {vysledek}")