
# Zadanie 1 – Walidacja danych użytkownika

# Pobranie danych od użytkownika
imie = input("Podaj swoje imię: ").strip()
nazwisko = input("Podaj swoje nazwisko: ").strip()

# Poprawienie formatu liter
imie = imie.capitalize()      # pierwsza litera duża, reszta mała
nazwisko = nazwisko.capitalize()

# Sprawdzenie poprawności danych
if imie.isalpha() and nazwisko.isalpha():
    print("Dane poprawne")
else:
    print("Błąd danych")



# Zadanie 2 – Kalkulator z rabatem

# Pobranie danych od użytkownika
cena = float(input("Podaj cenę produktu (zł): "))
ilosc = int(input("Podaj ilość produktu: "))

# Obliczenie wartości zamówienia
wartosc = cena * ilosc

# Obliczenie rabatu w procentach
if wartosc > 1000:
    rabat_proc = 15
elif wartosc > 600:
    rabat_proc = 10
elif wartosc > 300:
    rabat_proc = 5
else:
    rabat_proc = 0

# Obliczenie wartości rabatu i do zapłaty
rabat_kwota = wartosc * rabat_proc / 100
do_zaplaty = wartosc - rabat_kwota

# Wyświetlenie podsumowania
print(f"Wartość przed rabatem: {wartosc:.2f} zł")
print(f"Rabat: {rabat_kwota:.2f} zł ({rabat_proc}%)")
print(f"Do zapłaty: {do_zaplaty:.2f} zł")



# zadaniee 3
# liczba znaków
zdanie = input("Podaj zdanie: ")
liczba_znakow = (len(zdanie))
print(liczba_znakow)
# liczba słów
liczba_slow = len(zdanie.split())
print (liczba_slow)
# liczba liter a
litery_a = zdanie.count("a")
print (litery_a)
# czy zaczyna sie na wielką literę
wielka_litera = zdanie.startswith(tuple("ABCDEFGHIJKLMNOPQRSTUWXYZ"))
print (wielka_litera)
# tekst odwrócony
tekst_odwrucony = zdanie[::-1]
print (tekst_odwrucony)


# zadanie 4

# Tworzenie pustej listy zakupów
lista_zakupow = []

while True:
    produkt = input("Dodaj produkt do listy (wpisz 'koniec' aby zakończyć): ")
    if produkt.lower() == "koniec":  # warunek zakończenia pętli
        break
    lista_zakupow.append(produkt)  # dodanie produktu do list

print("Twoja lista zakupów:")
for idx, item in enumerate(lista_zakupow, start=1):
    print(f"{idx}. {item}")

# Liczba dodanych produktów
print(f"Liczba dodanych produktów: {len(lista_zakupow)}")


# zadanie 5
# lista od 1 do 50
lista_liczb = range (1, 51)

# zmienne
suma_parzystych = 0
liczby_suma = 0
licznik_parzystych = 0


print ("liczby parzyste od 1 do 50")
#obliczenia
for liczba in lista_liczb:
    if liczba % 2 == 0:
        print(liczba)
        suma_parzystych += liczba  # dodanie do sumy
        licznik_parzystych += 1  # zwiększenie licznika
#wyniki
print(f"Suma liczb parzystych: {suma_parzystych}")
print(f"Liczba liczb parzystych: {licznik_parzystych}")



# zadanie 6

login = "admin123"
haslo = "admin321"

max_prob = 3
prob = 0

while prob < max_prob:
    login_urzytkownika = input("Podaj Login: ")
    haslo_urzytkownika = input("Podaj Hasło: ")

    if login_urzytkownika == login and haslo_urzytkownika == haslo:
        print ("Zalogowano Poprawnie")
        break
    else:
        prob += 1
        print(f"Błędny login lub hasło. Pozostało prób: {max_prob - prob}")

if prob == max_prob:
    print("Konto zablokowane")

LOGIN = "admin"
HASLO = "1234"
