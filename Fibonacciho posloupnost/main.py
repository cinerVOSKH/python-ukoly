print("=" * 65)
print("  Králíci na královském ostrově Fridricha II. Štaufského")
print("=" * 65)

pocet_mesicu = int(input("Zadej počet měsíců simulace (1 až 12): "))

# Ochrana 
while pocet_mesicu < 1 or pocet_mesicu > 12:
    print("Počet měsíců musí být v rozmezí 1 až 12.")
    pocet_mesicu = int(input("Zadej počet měsíců simulace (1 až 12): "))

print("-" * 65)

a = 1          # počet párů v předchozím měsíci
b = 1          # počet párů v aktuálním měsíci
mesic = 1

while mesic <= pocet_mesicu:
    # První dva měsíce je vždy jen 1 pár
    if mesic == 1:
        pary = a
    else:
        pary = b

    print(f"Měsíc {mesic:2d} | Párů: {pary:3d} | " + "🐇" * pary)

    # Výpočet dalšího členu 
    if mesic >= 2:
        dopredu = a + b
        a = b
        b = dopredu

    mesic = mesic + 1

print("-" * 65)
print("Vaše Veličenstvo, simulace je dokončena.")