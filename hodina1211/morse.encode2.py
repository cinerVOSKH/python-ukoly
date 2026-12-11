#seznamy pro abecedu a Morseovku
abeceda = [
    "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
    "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"
]
morseovka = [
    ".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..", ".---", "-.-", ".-..", "--",
    "-.", "---", ".--.", "--.-", ".-.", "...", "-", "..-", "...-", ".--", "-..-", "-.--", "--.."
]


def odstran_diakritiku(text):
    s_diakritikou = ["Á", "Č", "Ď", "É", "Ě", "Í", "Ň", "Ó", "Ř", "Š", "Ť", "Ú", "Ů", "Ý", "Ž", "á", "č", "ď", "é", "ě", "í", "ň", "ó", "ř", "š", "ť", "ú", "ů", "ý", "ž"]
    bez_diakritiky = ["A", "C", "D", "E", "E", "I", "N", "O", "R", "S", "T", "U", "U", "Y", "Z", "a", "c", "d", "e", "e", "i", "n", "o", "r", "s", "t", "u", "u", "y", "z"]    
    
    text_vystup = ""
    j = 0
    while j < len(text):
        pismeno = text[j] 
        i = 0
        while i < len(s_diakritikou):
            if pismeno == s_diakritikou[i]:
                pismeno = bez_diakritiky[i]
                break
            i += 1
        text_vystup += pismeno   
        j += 1
    return text_vystup


def preloz_znak(hledany_znak):
    
    hledany_znak = hledany_znak.upper()
    i = 0
    while i < len(abeceda):
        if hledany_znak == abeceda[i]:
            return morseovka[i]
        i += 1
    return ""  

def zakoduj_vetu(veta):
   
    cisty_text = odstran_diakritiku(veta)
    
    vysledek = ""
    j = 0
    while j < len(cisty_text):
        znak = cisty_text[j]
        if znak == " ":
            
            vysledek += "/"
        else:
            preklad = preloz_znak(znak)
            if preklad != "":
                vysledek += preklad + "/"
        j += 1
    return vysledek

veta_uzivatele = input("Zadej větu: ")
vysledny_kod = zakoduj_vetu(veta_uzivatele)
print(vysledny_kod)