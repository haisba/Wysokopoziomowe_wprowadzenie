#zmienne i typy danych
imie = "Wiktoria"
nazwisko = "Kapela"
print(type(imie))
print(type(nazwisko))
wiek = 23
srednia = 4.55
print(type(wiek))
print(type(srednia))
czy_student = True
print(type(czy_student))

powitanie = "Cześć, "+imie+"!"
print(type(powitanie))
print(len(imie))
#ulatwianie
powitanie = f"cześć, {imie}! masz {wiek} lat"
print(powitanie)

#instrukcje warunkowe
wiekA = int(input("Podaj wiek: "))
if wiekA <18:
    print("jestes niepelnoletni")
elif wiekA<65:
    print("jestes dorosly")
else:
    print("jestes na emeryturze")

    #operatorzy porowanania

ma_legitymacje = True

if wiek >= 18 and ma_legitymacje:
    print("Możesz wejść, masz legitymacje i masz 18+.")
else:
    print("nie tym razem")

#pętle
# Zakres liczb: 0, 1, 2
for i in range(3):
    print(i)

# Iteracja po liście
owoce = ["jabłko", "kiwi", "arbuz"]
for owoc in owoce:
    print(owoc)

licznik = 0
while licznik < 3:
    print(f"Próba nr {licznik + 1}")
    licznik += 1

while True:
    wybor = input("Wybierz opcję (1-2) lub 'q' aby wyjść: ")
    if wybor == "q":
        break           # przerywa pętlę
    elif wybor == "1":
        print("Wybrałeś opcję 1")
    elif wybor == "2":
        print("Wybrałeś opcję 2")
    else:
        print("Nieznana opcja, spróbuj ponownie.")
        continue        # wraca na początek pętli
#listy

oceny = [5, 4, 3, 5, 4]
print("lista przed zmiana")
for ocen in oceny:
    print(ocen)
print("przed zmiana")
print(oceny[0])
print(oceny[-1])
print(len(oceny))
print("po zmianie")
oceny.append(2)
oceny.remove(3)
print(oceny[0])
print(oceny[-1])
print(len(oceny))

print("lista po zmianie")
for ocen in oceny:
    print(ocen)

#iteracja po liscie z indeksem
print("iteracja po liscie z indeksem")
for i, ocena in enumerate(oceny):
    print(f"Pozycja {i}: ocena {ocena}")

#czy istnieje
print("czy istnieje 5 w ocenach")
if 5 in oceny:
    print("Jest piątka!")

#slowniki
print("slowniki")
student = {
    "imie": "Wiktoria",
    "wiek": 23,
    "kierunek": "Informatyka"
}

print(student["imie"])
student["rok"] = 2
student["wiek"] = 24

#bezpieczny dostep get zwraca none zamiast bledu
print("funkcja get")
print(student.get("email"))
print(student.get("email", "brak"))


#iteracja po slowniku
print("iteracja po slowniku")
for klucz, wartosc in student.items():
    print(f"{klucz}: {wartosc}")


#lista slownikow
print("lista slownikow")
ksiazki = [
    {"tytul": "Pan Tadeusz", "autor": "Mickiewicz", "sztuk": 3},
    {"tytul": "Lalka", "autor": "Prus", "sztuk": 1},
    {"tytul": "Ferdydurke", "autor": "Gombrowicz", "sztuk": 0},
]

for ksiazka in ksiazki:
    print(f"{ksiazka['tytul']} — {ksiazka['autor']} (dostępne: {ksiazka['sztuk']})")


#funkcja
print("funkcja")
def powitaj(imie):
    print(f"Cześć, {imie}!")

powitaj("Wika")
powitaj("OLA")

#funkcja z wartoscia zwracalna
print("funkcja z wartoscia zwracalna")
def dodaj(a, b):
    return a + b

wynik = dodaj(3, 5)
print(wynik)

#parametry domyslne
print("parametry domyslne")
def powitaj(imie, godzina=12):
    if godzina < 12:
        print(f"Dzień dobry, {imie}!")
    else:
        print(f"Dobry wieczór, {imie}!")

powitaj("Wika")
powitaj("Wika", godzina=9)


#funkcja moze zwracac kkilka waertosci jako krotke
print("funkcja moze zwracac kilka wartosci jako krotke")
def statystyki(oceny):
    return min(oceny), max(oceny), sum(oceny) / len(oceny)

najnizsza, najwyzsza, srednia = statystyki([3, 5, 4, 2, 5])
print(f"Min: {najnizsza}, Max: {najwyzsza}, Średnia: {srednia:.2f}")