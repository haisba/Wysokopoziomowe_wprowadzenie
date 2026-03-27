ksiazki = [
    {"tytuł":"Hobbit", "autor":"Ele Len", "liczba_sztuk":3},
    {"tytuł":"BookB", "autor":"Niez Naj", "liczba_sztuk":6},
    {"tytuł":"Lalka", "autor":"Ele Len", "liczba_sztuk":2},
    {"tytuł":"Jesteś niezwykła", "autor":"Marta Brzoska", "liczba_sztuk":1},
    {"tytuł":"100 DNI ze słowami", "autor":"Monika Maj", "liczba_sztuk":4}
]

uzytkownicy = [
    {"login":"haisba", "password":"abcd", "rola":"czytelnik", "wypozyczone":[]},
    {"login":"wikson", "password":"qwerty", "rola":"czytelnik", "wypozyczone":[]},
    {"login":"example", "password":"asdfg", "rola":"czytelnik", "wypozyczone":[]}
]
#"panel logowania" login + haslo i sprawdza czy jest taki uzytkownik + liczba prób
def logowanie():
    attempts = 3
    while attempts > 0:
        login = input("Login: ")
        password = input("Password: ")

        for uzytkownik in uzytkownicy:
            if uzytkownik["login"] == login and uzytkownik["password"] == password:
                print("\nZalogowano pomyślnie\n")
                return uzytkownik

        attempts -= 1
        print(f"Niepoprawne dane, Limit prób: {attempts}")

    print("Brak prób. Program zakończony")
    exit()

# menu główne - wyswietlenie opcji
def menu_glowne():
    print("\n****** MENU GŁÓWNE *******")
    print("1. Przeglądaj katalog")
    print("2. Wypożycz książkę")
    print("3. Moje wypożyczenia")
    print("4. Wyloguj")

#funkcja do przejrzenia dostepnych ksiazek
def przegladanie_katalogu():
    print("\n****** MENU KATALOG *******")
    for ksiazka in ksiazki:
        print(f'tytuł: {ksiazka["tytuł"]}, autor: {ksiazka["autor"]}, dostępne: {ksiazka["liczba_sztuk"]}')

#do wypozyczenia ksiazek przez uzytkownika
def wypozyczenie_ksiazki(uzytkownik):
    tytul = input("Podaj tytuł książki do wypożyczenia: ")

    for ksiazka in ksiazki:
        if ksiazka["tytuł"].lower() == tytul.lower():
            if ksiazka["liczba_sztuk"] > 0:
                ksiazka["liczba_sztuk"] -= 1
                #dodanie ksiazki do listy uzytkownika
                uzytkownik["wypozyczone"].append(ksiazka["tytuł"])
                print(f'Wypożyczono: {ksiazka["tytuł"]}')
                return
            else:
                print("Brak dostępnych egzemplarzy")
                return

    print(f"Nie znaleziono książki: {tytul}")

#wyswietlanie zasobow uzytkownika
def moje_wypozyczenia(uzytkownik):
    print("******* TWOJE WYPOŻYCZENIA ******")
    if not uzytkownik["wypozyczone"]:
        print("Nie masz książek na swoim koncie")
    else:
        print("Masz wypozyczone:")
        for tytul in uzytkownik["wypozyczone"]:
            print(f"* {tytul}")


############### glowna aplikacja######################
def main():
    uzytkownik = logowanie()

    while True:
        menu_glowne()
        wybor = input("Wybierz opcję: ")

        if wybor == "1":
            przegladanie_katalogu()
        elif wybor == "2":
            wypozyczenie_ksiazki(uzytkownik)
        elif wybor == "3":
            moje_wypozyczenia(uzytkownik)
        elif wybor == "4":
            print(f'Wylogowano {uzytkownik["login"]}, do zobaczenia')
            break
        else:
            print("Zły wybór - nie ma takiej opcji")
            continue


#uruchomienie glowonej aplikacji
main()
