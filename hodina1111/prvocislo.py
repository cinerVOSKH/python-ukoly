n = int(input("Zadej celé číslo: "))

# zkoušíme dělitele od 2 do n-1 
prvocislo1 = n >= 2
kroky1 = 0
i = 2
while i < n:
    kroky1 += 1
    if n % i == 0:
        prvocislo1 = False
        break
    i += 1


prvocislo2 = n >= 2
kroky2 = 0
i = 2
while i * i <= n:
    kroky2 += 1
    if n % i == 0:
        prvocislo2 = False
        break
    i += 1

# --- Výpis ---
if prvocislo2:
    print("Číslo", n, "JE prvočíslo.")
else:
    print("Číslo", n, "NENÍ prvočíslo.")

print("Pomalá verze:", kroky1, "kroků")
print("Rychlá verze:", kroky2, "kroků")