import random
import string
import os

# === TWOJE ZAPISANE KONTA (aktualizowane automatycznie w tym pliku) ===
konta = [
    {'serwis': 'steam', 'konto': 'guf', 'haslo': 'un2X'},
]
# === KONIEC LISTY KONT ===


def zapisz_w_tym_pliku():
    sciezka = os.path.abspath(__file__)
    with open(sciezka, "r", encoding="utf-8") as plik:
        kod = plik.read()

    znacznik_start = "konta = ["
    znacznik_koniec = "# === KONIEC LISTY KONT ==="

    start_idx = kod.index(znacznik_start)
    koniec_idx = kod.index(znacznik_koniec)

    nowy_blok = "konta = [\n"
    for k in konta:
        nowy_blok += f"    {{'serwis': {repr(k['serwis'])}, 'konto': {repr(k['konto'])}, 'haslo': {repr(k['haslo'])}}},\n"
    nowy_blok += "]\n"

    zaktualizowany_kod = kod[:start_idx] + nowy_blok + kod[koniec_idx:]

    with open(sciezka, "w", encoding="utf-8") as plik:
        plik.write(zaktualizowany_kod)
    print("--> Zapisano zmiany w pliku generatora!")


def pokaz_liste():
    print("\n--- TWOJE ZAPISANE KONTA ---")
    if not konta:
        print("Brak zapisanych kont.")
        return False
    for i, k in enumerate(konta, start=1):
        print(f"{i}. Serwis: {k['serwis']} | Login: {k['konto']} | Hasło: {k['haslo']}")
    return True


while True:
    print("\n=== GENERATOR I BAZA KONT ===")
    print("1. Generator haseł (dodaj nowe konto)")
    print("2. Pokaż wszystkie zapisane konta")
    print("3. Edytuj konto")
    print("4. Usuń konto")
    print("5. Wyjście")

    wybor = input("Wybierz opcję (1-5): ")

    # 1. GENERATOR (z opcją wpisania własnego hasła) + ZAPIS W TYM PLIKU
    if wybor == "1":
        while True:
            try:
                dlugosc = int(input("\nPodaj długość hasła (min. 4): "))
                if dlugosc >= 4:
                    break
                print("Hasło musi mieć minimum 4 znaki!")
            except ValueError:
                print("Wpisz poprawną liczbę!")

        while True:
            try:
                ilosc = int(input("Ile propozycji wygenerować? (np. 5): "))
                if ilosc >= 1:
                    break
                print("Podaj liczbę większą od 0!")
            except ValueError:
                print("Wpisz poprawną liczbę!")

        uzyj_cyfr = input("Czy dodać cyfry? (t/n): ").lower() == "t"
        uzyj_znakow = input("Czy dodać znaki specjalne? (t/n): ").lower() == "t"

        znaki = string.ascii_letters
        if uzyj_cyfr:
            znaki += string.digits
        if uzyj_znakow:
            znaki += "!@#$%^&*()_+-="

        print("\nWygenerowane propozycje:")
        propozycje = []
        for i in range(1, ilosc + 1):
            haslo = "".join(random.choice(znaki) for _ in range(dlugosc))
            propozycje.append(haslo)
            print(f"{i}. {haslo}")

        opcja_wlasne = ilosc + 1
        print(f"{opcja_wlasne}. [Wpisz własne hasło - niezalecane]")

        if input("\nCzy zapisać konto z którymś z tych haseł? (t/n): ").lower() == "t":
            while True:
                try:
                    nr = int(input(f"Wybierz numer opcji (1-{opcja_wlasne}): "))
                    if 1 <= nr <= ilosc:
                        wybrane_haslo = propozycje[nr - 1]
                        break
                    elif nr == opcja_wlasne:
                        while True:
                            wybrane_haslo = input("Wpisz swoje własne hasło: ")
                            if wybrane_haslo.strip():
                                break
                            print("Hasło nie może być puste!")
                        break
                    else:
                        print(f"Podaj liczbę od 1 do {opcja_wlasne}!")
                except ValueError:
                    print("Wpisz poprawny numer!")

            serwis = input("Do czego to konto? (np. Gmail, Steam): ")
            konto = input("Podaj login lub e-mail: ")

            konta.append({
                "serwis": serwis,
                "konto": konto,
                "haslo": wybrane_haslo
            })
            zapisz_w_tym_pliku()

    # 2. POKAZANIE WSZYSTKICH KONT
    elif wybor == "2":
        pokaz_liste()

    # 3. EDYCJA
    elif wybor == "3":
        if pokaz_liste():
            try:
                nr = int(input("\nPodaj numer konta do edycji (0 = anuluj): "))
                if nr == 0:
                    continue
                if 1 <= nr <= len(konta):
                    wybrane = konta[nr - 1]
                    print(f"\nEdytujesz: {wybrane['serwis']} (wciśnij Enter, aby zostawić bez zmian)")

                    nowy_serwis = input(f"Nowy serwis [{wybrane['serwis']}]: ")
                    nowy_login = input(f"Nowy login [{wybrane['konto']}]: ")
                    nowe_haslo = input(f"Nowe hasło [{wybrane['haslo']}] (wpisz 'gen' aby wylosować nowe): ")

                    if nowy_serwis.strip():
                        wybrane["serwis"] = nowy_serwis
                    if nowy_login.strip():
                        wybrane["konto"] = nowy_login
                    if nowe_haslo.lower() == "gen":
                        pula = string.ascii_letters + string.digits + "!@#$%^&*"
                        wybrane["haslo"] = "".join(random.choice(pula) for _ in range(14))
                        print(f"Wylosowano nowe hasło: {wybrane['haslo']}")
                    elif nowe_haslo.strip():
                        wybrane["haslo"] = nowe_haslo

                    zapisz_w_tym_pliku()
                else:
                    print("Nie ma konta o takim numerze.")
            except ValueError:
                print("Wpisz poprawny numer!")

    # 4. USUWANIE
    elif wybor == "4":
        if pokaz_liste():
            try:
                nr = int(input("\nPodaj numer konta do USUNIĘCIA (0 = anuluj): "))
                if nr == 0:
                    continue
                if 1 <= nr <= len(konta):
                    usuwane = konta[nr - 1]
                    potwierdz = input(f"Na pewno usunąć '{usuwane['serwis']}' ({usuwane['konto']})? (t/n): ").lower()
                    if potwierdz == "t":
                        konta.pop(nr - 1)
                        zapisz_w_tym_pliku()
                else:
                    print("Nie ma konta o takim numerze.")
            except ValueError:
                print("Wpisz poprawny numer!")

    # 5. WYJŚCIE
    elif wybor == "5":
        print("Do zobaczenia!")
        break

    else:
        print("Nieznana opcja, wybierz 1-5.")
