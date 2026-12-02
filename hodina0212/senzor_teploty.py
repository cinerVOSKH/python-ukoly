def prumerna_hodnota(s):
    soucet = 0
    i = 0
    pocet_teplot = len(s)  
    while i < pocet_teplot:  
        soucet += s[i]
        i += 1
        
    if pocet_teplot == 0:
        return 0  
        
    return soucet / pocet_teplot



teploty = [2.1, 3.8, 5.4, 6.7, 5.2, 3.9, -5]
teploty.append(-15)  
teploty.sort()       
teploty.reverse()    

print(f"Seřazené teploty: {teploty}")
print(f"Průměrná teplota: {prumerna_hodnota(teploty)}")

print("-" * 30)

teploty_dalsi_tyden = [1, -2.5, -5.4]
print(f"Teploty další týden: {teploty_dalsi_tyden}")
print(f"Průměrná teplota dalšího týdne: {prumerna_hodnota(teploty_dalsi_tyden)}")