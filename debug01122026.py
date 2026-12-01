# ==============================================================================
# ZADANIA Z PYTHONA DO POPRAWY (DEBUG / CODE REVIEW) — I ROK INFORMATYKI
# Tematyka: if, elif, else, pętle for oraz while, klauzula else w pętlach
# ==============================================================================


# ------------------------------------------------------------------------------
# ZADANIE 1: Warunki brzegowe i elif vs if (if, elif, else)
# Cel: Wykrycie błędnej hierarchii warunków oraz sytuacji, w której niezależne if
#      nadpisują wynik wcześniejszego sprawdzenia.
#
# Oczekiwane działanie:
#   - Dla wyników >= 90 wypisuje "Wyróżnienie".
#   - Dla wyników [50, 90) wypisuje "Zaliczone".
#   - Dla wyników [0, 50) wypisuje "Niezdane".
#   - Dla wartości < 0 lub > 100 wypisuje "Błędne dane".
# ------------------------------------------------------------------------------

def zadanie_1():
    ocena_pkt = int(input("Podaj wynik (0-100): "))

    if ocena_pkt >= 50:
        status = "Zaliczone"
    elif ocena_pkt >= 90:
        status = "Wyróżnienie"
    elif ocena_pkt < 50:
        status = "Niezdane"
    else:
        status = "Błędne dane"

    print(status)


# ------------------------------------------------------------------------------
# ZADANIE 2: Modyfikacja listy podczas iteracji (for)
# Cel: Zauważenie, że usuwanie elementów z listy po indeksie w trakcie pętli for
#      przesuwa kolejne elementy i powoduje pomijanie części z nich
#      (oraz potencjalny IndexError).
#
# Oczekiwane działanie:
#   - Usunięcie wszystkich ujemnych wartości z listy i wypisanie:
#     [12.5, 0.0, 14.2, 9.8]
# ------------------------------------------------------------------------------

def zadanie_2():
    pomiary = [12.5, -1.0, 0.0, 14.2, -3.5, 9.8]
    new = []

    for i in range(len(pomiary)):
        if pomiary[i] >= 0:
            new.append(pomiary[i])

    print("Poprawne pomiary:", new)


# ------------------------------------------------------------------------------
# ZADANIE 3: Warunek stopu i aktualizacja zmiennej (while)
# Cel: Naprawa nieskończonej pętli oraz błędnego warunku zakończenia
#      przy czytaniu danych od użytkownika.
#
# Oczekiwane działanie:
#   - Wczytywanie liczb całkowitych aż do podania 0, obliczenie średniej z podanych
#     liczb (bez zera) oraz bezpieczne obsłużenie przypadku, gdy użytkownik poda 0
#     jako pierwszą liczbę.
# ------------------------------------------------------------------------------

def zadanie_3():
    suma = 0
    licznik = 0

    while True:
        liczba = int(input("Podaj liczbę (0 kończy): "))
        if liczba == 0:
            break
        suma += liczba
        licznik += 1

    srednia = suma / licznik
    print(f"Średnia: {srednia:.2f}")


# ------------------------------------------------------------------------------
# ZADANIE 4: Semantyka for ... else (for, else, break)
# Cel: Zrozumienie, kiedy wykonuje się blok else przypisany do pętli for
#      (wykonuje się tylko wtedy, gdy pętla zakończy się naturalnie,
#      bez napotkania break).
#
# Oczekiwane działanie:
#   - Jeśli program znajdzie dzielnik, powinien wypisać komunikat o liczbie
#     złożonej i przerwać dalsze sprawdzanie — nie powinien wypisywać, że liczba
#     jest pierwsza. (Dodatkowo warto zawęzić zakres sprawdzania).
# ------------------------------------------------------------------------------

def zadanie_4():
    n = int(input("Podaj liczbę całkowitą >= 2: "))

    for dzielnik in range(2, int(n ** 0.5) + 1):
        if n % dzielnik == 0:
            print(f"{n} nie jest liczbą pierwszą (dzieli się przez {dzielnik}).")
            break
    else:
        print(f"{n} jest liczbą pierwszą.")



# ------------------------------------------------------------------------------
# ZADANIE 5: Zagnieżdżone pętle i nadpisanie zmiennej sterującej (for, if, else)
# Cel: Wykrycie kolizji nazw zmiennych w pętlach zagnieżdżonych oraz błędnego
#      wcięcia / indeksowania w bloku warunkowym.
#
# Oczekiwane działanie:
#   - Dla każdego wiersza macierzy sprawdzenie, czy wszystkie elementy w danym
#     wierszu są parzyste. Jeśli występuje choć jedna liczba nieparzysta —
#     wypisuje informację o wierszu i przechodzi do kolejnego wiersza;
#     w przeciwnym razie wypisuje, że wiersz ma same liczby parzyste.
# ------------------------------------------------------------------------------

def zadanie_5():
    macierz = [
        [2, 4, 6],
        [1, 3, 5],
        [8, 2, 10]
    ]

    for i in range(len(macierz)):
        for n in range(len(macierz[i])):
            if macierz[i][n] % 2 != 0:
                print(f"Wiersz {i+1} zawiera liczbę nieparzystą.")
                break
        else:
            print(f"Wiersz {i+1} ma same liczby parzyste.")


if __name__ == "__main__":
    # Odkomentuj wybrane zadanie, aby przetestować i poprawić kod:
    #zadanie_1()
    #zadanie_2()
    #zadanie_3()
    #zadanie_4()
    #zadanie_5()
    pass
