# zpracování řady tydenních teplot

def prumerna_hodnota(s):
    soucet = 0
    i = 0
    while i < 7:
        pocet_teplot = len(s)
        soucet += s[i]
        i += 1
    return soucet / pocet_teplot


teploty = [2.1, 3.8, 5.4, 6.7, 5.2, 3.9, -5]
teploty.append(-15)
teploty.sort()
teploty.reverse()
print(f"průměrna teplota {teploty}: {prumerna_hodnota(teploty)}")
teploty_dalsi_tyden = [1, -2.5, -5.4,]
print(f"průměrna teplota {teploty_dalsi_tyden}: {prumerna_hodnota(teploty_dalsi_tyden)}")