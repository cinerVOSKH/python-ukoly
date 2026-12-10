def otoc_seznam(seznam):
    d_l = len(seznam)
    novy_seznam = [None] * d_l
    i = 0
    while i < d_l:
        novy_seznam[i] = seznam[d_l - 1 - i]
        i += 1
    return novy_seznam

puvodni = [1, 2, 3, 4, 5]
obraceny = otoc_seznam(puvodni)

print(f"Původní: {puvodni}")
print(f"Obrácený: {obraceny}")