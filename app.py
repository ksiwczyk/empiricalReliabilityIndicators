"""
Program do wyznaczania empirycznych wskaźników niezawodności.

Autor: Konrad Siwczyk
Przedmiot: Podstawy niezawodności
Prowadzący: mgr inż. A.Pawlak
Temat: Wyznaczenie empirycznych wskaźników niezawodności: F(t), R(t), f(t), λ(t), ET
       na podstawie próby losowej.
"""

import time
import matplotlib.pyplot as plt
from typing import List, Tuple


# Stałe konfiguracyjne
AUTOR = 'Konrad Siwczyk'
PRZEDMIOT = 'Podstawy niezawodności'
PROWADZACY_PRZEDMIOT = 'mgr inż. A.Pawlak'
TEMAT_ZADANIA = ('Wyznaczenie empirycznych wskaźników niezawodności: '
                 'F(t), R(t), f(t), λ(t), ET na podstawie próby losowej.')
KOMUNIKAT_BLEDU = 'Coś poszło nie tak, sprawdź ponownie.'
CZAS_OCZEKIWANIA = 2


def wyswietl_naglowek():
    """Wyświetla informacje powitalne programu."""
    print(f"AUTOR: \n{AUTOR}")
    print(f"{PRZEDMIOT}, {PROWADZACY_PRZEDMIOT}")
    print(f"Temat wykonywanego zadania: {TEMAT_ZADANIA}\n")


def pobierz_liczbe_calkowita(komunikat: str, walidacja=None) -> int:
    """
    Pobiera liczbę całkowitą od użytkownika z walidacją.

    Args:
        komunikat: Tekst wyświetlany użytkownikowi
        walidacja: Opcjonalna funkcja walidująca (zwraca True jeśli OK)

    Returns:
        Poprawnie wprowadzona liczba całkowita
    """
    while True:
        try:
            liczba = int(input(komunikat))
            if walidacja is None or walidacja(liczba):
                return liczba
            else:
                print(KOMUNIKAT_BLEDU)
        except ValueError:
            print("Błąd: Wprowadź liczbę całkowitą!")
        except KeyboardInterrupt:
            print("\nPrzerwano przez użytkownika.")
            exit(0)


def pobierz_dane() -> Tuple[List[int], int]:
    """
    Pobiera dane od użytkownika z pełną walidacją.

    Returns:
        Tuple zawierający listę danych i ich sumę
    """
    print("=" * 60)
    print("WPROWADZANIE DANYCH".center(60))
    print("=" * 60)

    liczba_danych = pobierz_liczbe_calkowita(
        "Podaj liczbę danych do zadeklarowania: ",
        lambda x: x > 0
    )

    suma_danych = pobierz_liczbe_calkowita(
        "Podaj sumę liczb danych: ",
        lambda x: x >= 0
    )

    print(f"\nLiczba danych: {liczba_danych}")
    print(f"Suma danych: {suma_danych}\n")

    wprowadzone_dane = []
    suma_tymczasowa = 0

    for i in range(1, liczba_danych + 1):
        pozostalo_elementow = liczba_danych - i + 1
        pozostala_suma = suma_danych - suma_tymczasowa

        print(f"\n[{i}/{liczba_danych}] Wprowadź {i}. liczbę: ", end="")

        liczba = pobierz_liczbe_calkowita(
            "",
            lambda x: x >= 0 and x <= pozostala_suma
        )

        wprowadzone_dane.append(liczba)
        suma_tymczasowa += liczba

        print(f"Aktualnie wprowadzone dane: {wprowadzone_dane}")
        print(f"Pozostało {pozostalo_elementow - 1} liczb do wprowadzenia.")
        print(f"Pozostała suma do rozdzielenia: {pozostala_suma - liczba}")

    # Walidacja końcowa sumy
    if suma_tymczasowa != suma_danych:
        print(f"\nBŁĄD: Suma wprowadzonych liczb ({suma_tymczasowa}) "
              f"nie zgadza się z zadeklarowaną sumą ({suma_danych})!")
        print("Wprowadź dane ponownie.")
        return pobierz_dane()

    print("\n" + "=" * 60)
    print("DANE WPROWADZONE POPRAWNIE")
    print("=" * 60)
    print(f"Dane: {wprowadzone_dane}")
    print(f"Suma: {suma_tymczasowa}")
    print("=" * 60)

    return wprowadzone_dane, suma_danych


def oblicz_dystrybuante(dane: List[int], suma: int):
    """
    Oblicza i wyświetla empiryczną dystrybuantę F*(t).

    Args:
        dane: Lista wartości danych
        suma: Suma wszystkich danych
    """
    print("\n" + "=" * 60)
    print("OBLICZANIE DYSTRYBUANTY F*(t)")
    print("=" * 60)
    time.sleep(CZAS_OCZEKIWANIA)

    wyniki = [0.0]  # F*(0) = 0
    suma_skumulowana = 0

    for i, wartosc in enumerate(dane, start=1):
        suma_skumulowana += wartosc
        dystrybuanta = suma_skumulowana / suma
        wyniki.append(round(dystrybuanta, 3))
        print(f"F*({i}) = {wyniki[i]:.3f}")

    # Wykres
    plt.figure(figsize=(10, 6))
    plt.plot(range(len(wyniki)), wyniki, marker='o', linewidth=2)
    plt.grid(True, alpha=0.3)
    plt.xlabel('t')
    plt.ylabel('F*(t)')
    plt.title('Empiryczna dystrybuanta F*(t)')
    plt.tight_layout()
    plt.show()


def oblicz_niezawodnosc(dane: List[int], suma: int):
    """
    Oblicza i wyświetla empiryczną funkcję niezawodności R*(t).

    Args:
        dane: Lista wartości danych
        suma: Suma wszystkich danych
    """
    print("\n" + "=" * 60)
    print("OBLICZANIE FUNKCJI NIEZAWODNOŚCI R*(t)")
    print("=" * 60)
    time.sleep(CZAS_OCZEKIWANIA)

    wyniki = [1.0]  # R*(0) = 1
    suma_skumulowana = 0

    for i, wartosc in enumerate(dane, start=1):
        suma_skumulowana += wartosc
        niezawodnosc = (suma - suma_skumulowana) / suma
        wyniki.append(round(niezawodnosc, 3))
        print(f"R*({i}) = {wyniki[i]:.3f}")

    # Wykres
    plt.figure(figsize=(10, 6))
    plt.plot(range(len(wyniki)), wyniki, marker='o', linewidth=2, color='green')
    plt.grid(True, alpha=0.3)
    plt.xlabel('t')
    plt.ylabel('R*(t)')
    plt.title('Empiryczna funkcja niezawodności R*(t)')
    plt.tight_layout()
    plt.show()


def oblicz_gestosc(dane: List[int], suma: int):
    """
    Oblicza i wyświetla empiryczną funkcję gęstości prawdopodobieństwa f*(t).

    Args:
        dane: Lista wartości danych
        suma: Suma wszystkich danych
    """
    print("\n" + "=" * 60)
    print("OBLICZANIE FUNKCJI GĘSTOŚCI PRAWDOPODOBIEŃSTWA f*(t)")
    print("=" * 60)

    if len(dane) >= 10:
        print("UWAGA: Przy obliczaniu gęstości zalecane jest maksymalnie 9 liczb!")
        odpowiedz = input("Czy chcesz kontynuować? (t/n): ").lower()
        if odpowiedz != 't':
            return

    time.sleep(CZAS_OCZEKIWANIA)

    wyniki = [0.0]  # f*(0) = 0

    print(f"f*(0) = 0.000")

    for i, wartosc in enumerate(dane, start=1):
        # Zakładamy Δt = 1
        gestosc = wartosc / suma
        wyniki.append(round(gestosc, 3))
        print(f"f*({i}) = {wyniki[i]:.3f}")

    # Wykres
    plt.figure(figsize=(10, 6))
    plt.bar(range(len(wyniki)), wyniki, alpha=0.7, color='orange')
    plt.plot(range(len(wyniki)), wyniki, marker='o', linewidth=2, color='red')
    plt.grid(True, alpha=0.3)
    plt.xlabel('t')
    plt.ylabel('f*(t)')
    plt.title('Empiryczna funkcja gęstości prawdopodobieństwa f*(t)')
    plt.tight_layout()
    plt.show()


def oblicz_intensywnosc_uszkodzen(dane: List[int], suma: int):
    """
    Oblicza i wyświetla empiryczną funkcję intensywności uszkodzeń λ*(t).

    Args:
        dane: Lista wartości danych
        suma: Suma wszystkich danych
    """
    print("\n" + "=" * 60)
    print("OBLICZANIE FUNKCJI INTENSYWNOŚCI USZKODZEŃ λ*(t)")
    print("=" * 60)

    if len(dane) >= 10:
        print("UWAGA: Przy obliczaniu intensywności zalecane jest maksymalnie 9 liczb!")
        odpowiedz = input("Czy chcesz kontynuować? (t/n): ").lower()
        if odpowiedz != 't':
            return

    time.sleep(CZAS_OCZEKIWANIA)

    wyniki = [0.0]  # λ*(0) = 0

    print(f"λ*(0) = 0.000")

    suma_skumulowana = 0

    for i, wartosc in enumerate(dane, start=1):
        pozostala_suma = suma - suma_skumulowana
        if pozostala_suma > 0:
            # λ*(t) = f*(t) / R*(t)
            # Zakładamy Δt = 1
            intensywnosc = wartosc / pozostala_suma
            wyniki.append(round(intensywnosc, 3))
            print(f"λ*({i}) = {wyniki[i]:.3f}")
        else:
            wyniki.append(0.0)
            print(f"λ*({i}) = 0.000 (brak pozostałych elementów)")

        suma_skumulowana += wartosc

    # Wykres
    plt.figure(figsize=(10, 6))
    plt.plot(range(len(wyniki)), wyniki, marker='o', linewidth=2, color='red')
    plt.grid(True, alpha=0.3)
    plt.xlabel('t')
    plt.ylabel('λ*(t)')
    plt.title('Empiryczna funkcja intensywności uszkodzeń λ*(t)')
    plt.tight_layout()
    plt.show()


def oblicz_et(dane: List[int], suma: int):
    """
    Oblicza i wyświetla wskaźnik ET (średni czas trwałości) z dystrybuanty F*(t).

    Args:
        dane: Lista wartości danych
        suma: Suma wszystkich danych
    """
    print("\n" + "=" * 60)
    print("OBLICZANIE WSKAŹNIKA ET (ŚREDNI CZAS TRWAŁOŚCI)")
    print("=" * 60)

    if len(dane) != 10:
        print("UWAGA: Optymalna liczba danych dla ET to 10.")
        odpowiedz = input("Czy chcesz kontynuować? (t/n): ").lower()
        if odpowiedz != 't':
            return

    time.sleep(CZAS_OCZEKIWANIA)

    # Obliczamy dystrybuantę
    dystrybuanta = [0.0]
    suma_skumulowana = 0

    for i, wartosc in enumerate(dane, start=1):
        suma_skumulowana += wartosc
        f_t = suma_skumulowana / suma
        dystrybuanta.append(round(f_t, 3))
        print(f"F*({i}) = {dystrybuanta[i]:.3f}")

    # Obliczamy ET jako sumę R*(t) dla t = 1, 2, 3, ...
    # ET = ∑ R*(t) = ∑ [1 - F*(t)]
    skladniki_et = []

    print("\nObliczanie składników ET:")
    for i in range(1, len(dystrybuanta)):
        r_t = 1 - dystrybuanta[i]
        skladniki_et.append(r_t)
        print(f"R*({i}) = {r_t:.3f}")

    et = sum(skladniki_et)

    print("\n" + "=" * 60)
    print(f"ŚREDNI CZAS TRWAŁOŚCI ET = {et:.3f}")
    print("=" * 60)

    # Wykres
    plt.figure(figsize=(10, 6))
    plt.plot([et], [0], marker='X', markersize=20, color='red',
             label=f'ET = {et:.3f}')
    plt.axvline(x=et, color='red', linestyle='--', alpha=0.5)
    plt.grid(True, alpha=0.3)
    plt.xlabel('ET')
    plt.title(f'Średni czas trwałości ET = {et:.3f}')
    plt.legend()
    plt.tight_layout()
    plt.show()


def wyswietl_menu():
    """Wyświetla menu główne programu."""
    print("\n" + "=" * 60)
    print("MENU".center(60))
    print("=" * 60)
    print("1. Obliczanie dystrybuanty F*(t)")
    print("2. Obliczanie funkcji niezawodności R*(t)")
    print("3. Obliczanie funkcji gęstości prawdopodobieństwa f*(t)")
    print("4. Obliczanie funkcji intensywności uszkodzeń λ*(t)")
    print("5. Obliczanie ET (średni czas trwałości)")
    print("6. Wprowadź nowe dane")
    print("7. Koniec programu")
    print("=" * 60)


def main():
    """Główna funkcja programu."""
    wyswietl_naglowek()

    # Pobieranie danych
    dane, suma = pobierz_dane()

    # Główna pętla programu
    while True:
        wyswietl_menu()

        wybor = input('Kliknij liczbę od 1 do 7, aby wybrać opcję: ')

        if wybor == '1':
            oblicz_dystrybuante(dane, suma)
        elif wybor == '2':
            oblicz_niezawodnosc(dane, suma)
        elif wybor == '3':
            oblicz_gestosc(dane, suma)
        elif wybor == '4':
            oblicz_intensywnosc_uszkodzen(dane, suma)
        elif wybor == '5':
            oblicz_et(dane, suma)
        elif wybor == '6':
            dane, suma = pobierz_dane()
        elif wybor == '7':
            print("\n" + "=" * 60)
            print("KONIEC PROGRAMU")
            print("=" * 60)
            time.sleep(CZAS_OCZEKIWANIA)
            break
        else:
            print(f"\n{KOMUNIKAT_BLEDU} Wybierz liczbę od 1 do 7.")
            time.sleep(CZAS_OCZEKIWANIA)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram przerwany przez użytkownika.")
        exit(0)
    except Exception as e:
        print(f"\n\nWystąpił nieoczekiwany błąd: {e}")
        exit(1)
