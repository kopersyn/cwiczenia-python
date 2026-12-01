#a = input("Podaj ciag znakow: ")
#samogloski = {'a', 'e', 'i', 'o', 'u', 'y'}

#found = set(a.lower()) & samogloski

#print(f'znalezione: {found}')

#zad2

detektor_a = [102,105,108,110,115,120]
detektor_b = [105,110,118,122,125]
samoA = []
oba = []

for x in range(len(detektor_a)):
    if detektor_a[x] in detektor_b:
        oba.append(detektor_a[x])
    elif detektor_a[x] not in detektor_b:
        samoA.append(detektor_a[x])

#print(f'wspolna: {oba}')
#print(f'tylko w a: {samoA}')

# zad 3

liczby = {3,7,12,15,22,25,30,33,40}
podzielne_3 = {x for x in liczby if x % 3 == 0}
podzielne_5 = {x for x in liczby if x % 5 == 0}

#print(f"podzielne na 3: {podzielne_3}, na 5: {podzielne_5}")

# zad 4
sq = set()
for i in range(1,16):
    sq.add(i)

for x in range(1,16):
    if x % 2 != 0:
        sq.remove(x)

#print(sq)

# zad 5
emails = ["jan@cern.ch", "anna@desy.de", 
          "piotr@cern.ch", "maria@bnl.gov", 
          "krzysztof@desy.de", "ewa@cern.ch"
          ]
mail = set()

for e in range(len(emails)):
    index = emails[e].find("@")
    cut = emails[e][index:]
    mail.add(cut)

#print(mail)

#zad 6
pomiary = [[1.2, 3.4, 1.2], 
           [5.6, 3.4, 7.8],
           [9.0, 5.6, 1.2]]
unikalne = set()

for wiersz in pomiary:
    for liczba in wiersz:
        unikalne.add(liczba)
    
#print(unikalne)

# zad 7 KOD DO POPRAWY:
unikalne_liczby = {5, 8, 12, 15, 20}

unikalne_liczby = {
    liczba for liczba in unikalne_liczby
    if liczba >= 10
}

#print(unikalne_liczby)

# zad 8
wyniki = set()
pierwiastki = ["wodor", "hel", "wodor", "lit", "hel"]
for p in pierwiastki:
    wyniki.add(p)
#print(wyniki)

# zad 9
moje_elementy = {"elektron", "pozyton",
                 "foton"}

for i in moje_elementy:
    print(i)

# zad 10
parametry = [100, 200, ("timeout", 30), 400]
unikalne_parametry = set()

for p in parametry:
    unikalne_parametry.add(p)

print(unikalne_parametry)