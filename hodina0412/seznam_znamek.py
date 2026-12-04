
znamky = [5,2,1,3,2,4,3,1,2]        # seznam znamek
while 5 in znamky:
    znamky.remove(5)
print (znamky)
print()

# znamky.remove(5)
# print (znamky)

while 5 in znamky:
    znamky.remove(5)
    print (znamky)

znamky = [5,2,1,3,5,4,3,1,2,1,5]

pocet_prvku = len(znamky)
i=1
while i <= pocet_prvku:
    vybrany_prvek = znamky.pop(0)
    if vybrany_prvek != 5:
        znamky.append(vybrany_prvek)
    i += 1
print (znamky)
print()


znamky = [5,2,1,3,5,4,3,1,2,1,5]
i=0
while i< len(znamky):
    if znamky[i] == 5:
        znamky.pop(i)
    i +=1
print (znamky)