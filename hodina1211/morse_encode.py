
# funkce, která odstraní diakritiku velkých písmen
def no_diakr(text):
    s_diakritikou = ["Á", "Č", "Ď", "É", "Ě", "Í", "Ň", "Ó", "Ř", "Š", "Ť", "Ú", "Ů", "Ý", "Ž"]
    bez_diakritiky = ["A", "C", "D", "E", "E", "I", "N", "O", "R", "S", "T", "U", "U", "Y", "Z"]    
    text_vystup = ""
    j = 0
    while j < len(text):
        pismeno = text[j] 
        i = 0
        while i < len(s_diakritikou):
            if pismeno == s_diakritikou[i]:
                pismeno == bez_diakritiky[i]
                break
            i += 1
        j += 1
        text_vystup += pismeno   
    return text_vystup

veta = "Křoví Krásný Kočička"
veta2 = veta.upper()
print(veta,)
print(no_diakr(veta))
