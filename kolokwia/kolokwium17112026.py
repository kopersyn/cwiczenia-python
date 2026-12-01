# grupa wtorkowa GL01

import numpy as np
import matplotlib.pyplot as plt

# ==============================================================================
# ZADANIE 1 (Inżynieria Materiałowa): Formatowanie parametrów próbki (f-strings)
# ==============================================================================
nazwa_materialu = 'Stal nierdzewna 316L'
modul_younga = 193.546

print(f"Materiał: {nazwa_materialu} ma moduł Younga równy {modul_younga:.2f} GPa.")


# ==============================================================================
# ZADANIE 2 (Inżynieria Materiałowa): Unikalne defekty krystaliczne (Zbiory)
# ==============================================================================
defekty = ['wakancja', 'dyslokacja krawędziowa', 'wakancja',
           'dyslokacja śrubowa', 'dyslokacja krawędziowa', 'granica ziarna']

def zadanie_2(defekty):
    unikalne = set(defekty)          # 1. usunięcie duplikatów
    lista = list(unikalne)           # 2. konwersja na listę
    lista.sort()                     # 3. sortowanie alfabetyczne
    return lista                     # 4. zwrot wyniku

print(zadanie_2(defekty))


# ==============================================================================
# ZADANIE 3: Ceny artykułów papierniczych (słownik)
# ==============================================================================
ceny_artykulow = {'zeszyt_A4': 12.5, 'dlugopis': 3.5, 'zakreslacz': 5.0, 'notatnik': 15.0}

def zadanie_3(ceny_artykulow):
    suma_cen = sum(ceny_artykulow.values())
    najdrozszy = max(ceny_artykulow, key=ceny_artykulow.get)
    return (suma_cen, najdrozszy)

print(zadanie_3(ceny_artykulow))


# ==============================================================================
# ZADANIE 4: Pole trójkąta (wzór wyznacznikowy)
# ==============================================================================
x1, y1 = 111, 0
x2, y2 = 41, 3
x3, y3 = -2, -3
wierzcholki = [(x1, y1), (x2, y2), (x3, y3)]

def zadanie_4(wierzcholki):
    (x1, y1), (x2, y2), (x3, y3) = wierzcholki
    pole = 0.5 * abs(x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2))
    return round(pole, 2)

print(zadanie_4(wierzcholki))


# ==============================================================================
# ZADANIE 5: Wykres funkcji sin(x)
# ==============================================================================
def zadanie_5():
    x = np.linspace(0, 2 * np.pi, 100)
    y = np.sin(x)

    plt.plot(x, y)
    plt.title("Wykres funkcji sin(x)")
    plt.xlabel("x")
    plt.ylabel("sin(x)")
    plt.grid(True)
    plt.show()

zadanie_5()