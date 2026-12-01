# grupa poniedzialkowa GL02

import numpy as np
import matplotlib.pyplot as plt

# ==============================================================================
# ZADANIE 1: Formatowanie parametrów próbki (f-strings)
# ==============================================================================
nazwa_probki = 'Tytan Ti-Grade-5'
gestosc = 4.4302

# UWAGA: dopasuj tekst do dokładnego komunikatu z polecenia
print(f"Próbka: {nazwa_probki} ma gęstość równą {gestosc:.2f} g/cm3.")


# ==============================================================================
# ZADANIE 2: Unikalne dodatki stopowe (Zbiory)
# ==============================================================================
dodatki = ['Chrom', 'Nikiel', 'Chrom', 'Mangan', 'Nikiel', 'Tytan']

def zadanie_2(dodatki):
    unikalne = set(dodatki)      # 1. usunięcie duplikatów
    lista = list(unikalne)       # 2. konwersja na listę
    lista.sort()                 # 3. sortowanie alfabetyczne
    return lista                 # 4. zwrot (['Chrom', 'Mangan', 'Nikiel', 'Tytan'])

print(zadanie_2(dodatki))


# ==============================================================================
# ZADANIE 4: Odległość euklidesowa – punkt najdalszy od startowego
# ==============================================================================
def zadanie_4(punkty, punkt_startowy):
    x0, y0 = punkt_startowy
    return max(punkty, key=lambda p: (p[0] - x0) ** 2 + (p[1] - y0) ** 2)

print(zadanie_4([(1, 2), (5, 5), (-3, 4), (0, 0)], (0, 0)))   # (5, 5)


# ==============================================================================
# ZADANIE 5: Wykres funkcji cosinus
# ==============================================================================
def zadanie_5():
    x = np.linspace(0, np.pi, 100)
    y = np.cos(x)

    plt.plot(x, y)
    plt.title("Wykres funkcji cos(x)")
    plt.xlabel("x")
    plt.ylabel("cos(x)")
    plt.grid(True)
    plt.show()

zadanie_5()