def cifra(hodnota):
    if hodnota < 10:
        return str(hodnota)
    else:
        return chr(hodnota + 55)


def fromDec(cislo, zaklad):

    if cislo < 0:
        return None

    if zaklad != 2 and zaklad != 8 and zaklad != 10 and zaklad != 16:
        return None

    prevedene_cislo = ""

    if cislo == 0:
        return "0"

    while cislo > 0:
        zbytek = cislo % zaklad
        cislo = cislo // zaklad
        prevedene_cislo = cifra(zbytek) + prevedene_cislo

    return prevedene_cislo


print("DEC | BIN | OCT | HEX")
print("---------------------")

cislo = 0

while cislo <= 20:
    print(cislo, "|", fromDec(cislo, 2), "|", fromDec(cislo, 8), "|", fromDec(cislo, 16))
    cislo = cislo + 1


print("Test neplatneho cisla:", fromDec(-5, 2))
print("Test neplatneho zakladu:", fromDec(10, 5))