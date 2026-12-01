# ==============================================================================
# ZADANIE 1: Liczby pierwsze w zadanym zakresie (od 2 do 50)
# ==============================================================================
# Opis:
# Dla każdej liczby całkowitej n od 2 do 50 sprawdź w pętli for, czy jest
# liczbą pierwszą. Wypisz informację, czy n jest liczbą pierwszą (if), czy
# złożoną (else), oraz zwróć listę znalezionych liczb pierwszych.
def zadanie_1():
    pierwsze = []

    for n in range(2, 51):
        czy_pierwsza = True
        for d in range(2, int(n ** 0.5) + 1):
            if n % d == 0:
                czy_pierwsza = False
                break

        if czy_pierwsza:
            print(f"{n} jest liczbą pierwszą")
            pierwsze.append(n)
        else:
            print(f"{n} jest liczbą złożoną")

    return pierwsze

#print("Liczby pierwsze:", zadanie_1())

# ==============================================================================
# ZADANIE 2: Suma wyrazów ciągu arytmetycznego z filtrem
# ==============================================================================
# Opis:
# Dany jest ciąg arytmetyczny o pierwszym wyrazie a1 = -12 i różnicy r = 3,
# liczący 20 wyrazów. Wygeneruj kolejne wyrazy w pętli for i zsumuj te, które
# są dodatnie (if), a dla niedodatnich wypisz komunikat o pominięciu (else).
# Zwróć obliczoną sumę wyrazów dodatnich.
def zadanie_2(a1=-12, r=3, n=20):
    suma = 0

    for i in range(n):
        wyraz = a1 + i * r

        if wyraz > 0:
            suma += wyraz
        else:
            print(f"Pomijam wyraz {wyraz} (niedodatni)")

    return suma


#print("Suma wyrazów dodatnich:", zadanie_2())

# ==============================================================================
# ZADANIE 3: Wartości funkcji kwadratowej powyżej progu
# ==============================================================================
# Opis:
# Dla argumentów x ze zbioru [-4, -2, -1, 0, 1, 2, 4, 6] oblicz wartość
# funkcji f(x) = x^2 - 3x - 4. Jeśli f(x) > 0, dodaj argument x do listy
# dodatnie_x (if), w przeciwnym razie wypisz wartość f(x) (else).
# Zwróć listę dodatnie_x.
def zadanie_3(argumenty):
    dodatnie_x = []

    for x in argumenty:
        f = x ** 2 - 3 * x - 4

        if f > 0:
            dodatnie_x.append(x)
        else:
            print(f"f({x}) = {f}")

    return dodatnie_x


#print("dodatnie_x:", zadanie_3([-4, -2, -1, 0, 1, 2, 4, 6]))


# ==============================================================================
# ZADANIE 4: Liczby podzielne przez 4 lub 7 w zakresie od 1 do 100
# ==============================================================================
# Opis:
# Przejrzyj liczby całkowite od 1 do 100. Zlicz, ile z nich dzieli się
# bez reszty przez 4 lub 7 (if), a ile nie spełnia żadnego z tych warunków (else).
# Zwróć krotkę (podzielne, niepodzielne).
def zadanie_4():
    podzielne = 0
    niepodzielne = 0
    for n in range(1,101):
        if n % 4 == 0 or n % 7 == 0:
            podzielne += 1 
        else:
            niepodzielne += 1
    return podzielne, niepodzielne

#print(zadanie_4())

# ==============================================================================
# ZADANIE 5: Przybliżenie liczby pi szeregiem Leibniza (1000 wyrazów)
# ==============================================================================
# Opis:
# Oblicz przybliżenie pi na podstawie 1000 wyrazów szeregu:
# pi / 4 ≈ suma_{k=0}^{999} (-1)^k / (2k + 1)
# W pętli for użyj warunku if / else do naprzemiennego dodawania i odejmowania
# kolejnych ułamków, wypisz wynik pomnożony przez 4 oraz go zwróć.
def zadanie_5(liczba_wyrazow=1000):
    suma = 0

    for k in range(liczba_wyrazow):
        ulamek = 1 / (2 * k + 1)

        if k % 2 == 0:
            suma += ulamek
        else:
            suma -= ulamek

    pi = 4 * suma
    print(f"Przybliżenie pi: {pi}")
    return pi


#zadanie_5()

# ==============================================================================
# ZADANIE 6: Weryfikacja nierówności trójkąta
# ==============================================================================
# Opis:
# Dla każdej trójki długości odcinków z listy `trojki` sprawdź, czy można z niej
# zbudować trójkąt (suma dwóch krótszych boków jest większa od najdłuższego).
# Wypisz "Trójkąt istnieje" (if) lub "Nie tworzy trójkąta" (else), oraz zwróć
# liczbę poprawnych trójkątów.
def zadanie_6(trojki):
    liczba = 0

    for a, b, c in trojki:
        krotszy1, krotszy2, najdluzszy = sorted((a, b, c))

        if krotszy1 + krotszy2 > najdluzszy:
            print(f"{(a, b, c)}: Trójkąt istnieje")
            liczba += 1
        else:
            print(f"{(a, b, c)}: Nie tworzy trójkąta")

    return liczba


print("Liczba trójkątów:", zadanie_6([(3, 4, 5), (1, 2, 3), (5, 5, 5), (2, 2, 7), (6, 8, 10)]))

# ==============================================================================
# ZADANIE 7: Największy wspólny dzielnik (NWD) przez przegląd dzielników
# ==============================================================================
# Opis:
# Dla danych dwóch liczb całkowitych dodatnich a i b przejrzyj w pętli for
# liczby od 1 do min(a, b). Jeśli liczba dzieli zarówno a, jak i b, zaktualizuj
# zmienną nwd (if), w przeciwnym razie przejdź dalej (else). Zwróć nwd.
def zadanie_7(a, b):
    nwd = 1

    for i in range(1, min(a, b) + 1):
        if a % i == 0 and b % i == 0:
            nwd = i
        else:
            continue

    return nwd


print("NWD(48, 36):", zadanie_7(48, 36))


# ==============================================================================
# ZADANIE 8: Wariancja próbkowa zbioru liczb i analiza odchyleń
# ==============================================================================
# Opis:
# Oblicz średnią arytmetyczną z listy `dane`, a następnie w pętli for oblicz sumę
# kwadratów odchyleń (x_i - x_sr)^2. Jeśli odchylenie jest dodatnie, wypisz
# informację o odchyleniu dodatnim (if), w przeciwnym razie — niedodatnim (else).
# Zwróć wariancję próbkową (dzielenie przez n - 1).
def zadanie_8(dane):
    srednia = sum(dane) / len(dane)
    suma_kwadratow = 0

    for x in dane:
        odchylenie = x - srednia

        if odchylenie > 0:
            print(f"{x}: odchylenie dodatnie ({odchylenie})")
        else:
            print(f"{x}: odchylenie niedodatnie ({odchylenie})")

        suma_kwadratow += odchylenie ** 2

    return suma_kwadratow / (len(dane) - 1)


print("Wariancja:", zadanie_8([2, 4, 4, 4, 5, 5, 7, 9]))


# ==============================================================================
# ZADANIE 9: Silnia iteracyjna z kontrolą znaku
# ==============================================================================
# Opis:
# Dla listy `liczby` przejrzyj elementy w pętli for. Jeśli liczba jest >= 0,
# oblicz jej silnię n! (if) i zapisz w słowniku wyników; jeśli jest ujemna,
# wypisz komunikat, że silnia dla liczb ujemnych nie jest zdefiniowana (else).
# Zwróć słownik {n: n!} dla liczb nieujemnych.
def zadanie_9(liczby):
    wyniki = {}
    for liczba in liczby:
        if liczba < 0:
            print("Silnia jest zdefiniowana dla liczb nieujemnych.")
        else:
            wynik = 1
            for i in range(2,liczba+1):
                wynik*=i
            wyniki[liczba] = wynik
    return wyniki

print(zadanie_9([2,4,-2]))


# ==============================================================================
# ZADANIE 10: Miejsca zerowe i znak funkcji liniowej na siatce
# ==============================================================================
# Opis:
# Dla funkcji g(x) = 2.5x - 7.5 sprawdź wartości w podanych punktach z listy `punkty_x`.
# W pętli for sprawdź, czy g(x) >= 0 (if — wypisz "wartość nieujemna"), czy
# g(x) < 0 (else — wypisz "wartość ujemna"), oraz zlicz i zwróć, ile punktów dało
# wynik ściśle dodatni.
def zadanie_10(punkty_x):
    dodatnie = 0

    for x in punkty_x:
        g = 2.5 * x - 7.5

        if g >= 0:
            print(f"g({x}) = {g}: wartość nieujemna")
            if g > 0:
                dodatnie += 1
        else:
            print(f"g({x}) = {g}: wartość ujemna")

    return dodatnie


print("Liczba punktów z g(x) > 0:", zadanie_10([-2, 0, 1, 3, 4, 5]))
