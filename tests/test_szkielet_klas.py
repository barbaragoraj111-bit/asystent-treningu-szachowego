import pytest
from datetime import date
from szkielet_klas import SesjaTreningowa
from szkielet_klas import Ksiazka, Debiuty, ZadaniaTaktyka, ZadaniaGraPozycyjna, ZadaniaKoncowki, PartieSkomentowane, PartieTreningowe, Turniej


# Pomocnicza klasa (atrapa) potrzebna tylko do testowania SesjaTreningowa.
# SesjaTreningowa jest klasą abstrakcyjną, więc nie da się jej utworzyć bezpośrednio,
# a dzięki tej małej klasie testujemy samego rodzica bez zależności od Debiuty itp.
class PomocniczaSesja(SesjaTreningowa):
    def kategoria(self) -> str:
        return "Test"

# Test 1 (Abstrakcja): sprawdzamy, czy Python zablokuje utworzenie klasy bazowej.
# with pytest.raises(TypeError) oznacza: "test przejdzie na zielono, jeśli kod w środku rzuci TypeError".
def test_nie_mozna_utworzyc_abstrakcyjnej_sesji():
    with pytest.raises(TypeError):
        SesjaTreningowa(czas_minuty=30)

# Test 2 (Normalne działanie): tworzymy poprawną sesję na 90 minut
# i za pomocą assert upewniamy się, że czas_godziny() zwróci dokładnie 1.5 godziny.
def test_czas_godziny():
    sesja = PomocniczaSesja(czas_minuty=90)
    assert sesja.czas_godziny() == 1.5

# Test 3 (Przypadek brzegowy): sprawdzamy dokładną granicę, czyli czas równy 0 minut.
# Jeśli w kodzie byłby błąd (< 0 zamiast <= 0), program przepuściłby zerowy trening —
# ten test wymaga, żeby dla 0 od razu poleciał ValueError.
def test_czas_zero_rzuca_blad():
    # przypadek brzegowy
    with pytest.raises(ValueError):
        PomocniczaSesja(czas_minuty=0)

# Test 4 (Błędne dane): celowo podajemy ujemny czas (-15 minut)
# i sprawdzamy, czy walidacja w SesjaTreningowa zablokuje to błędem ValueError.
def test_czas_ujemny_rzuca_blad():
    # błędne dane
    with pytest.raises(ValueError):
        PomocniczaSesja(czas_minuty=-15)

# Test 5 (Formatowanie __str__): wywołujemy str(sesja) i sprawdzamy,
# czy w gotowym tekście pojawia się nazwa kategorii ("Test") oraz czas trwania.
def test_str_zawiera_kategorie_i_czas():
    sesja = PomocniczaSesja(czas_minuty=60, notatka="Rozgrzewka")
    tekst = str(sesja)
    assert "Test" in tekst
    assert "60" in tekst or "1.0" in tekst


# Test 6 (Wartości domyślne): tworzymy sesję, podając tylko czas_minuty,
# i sprawdzamy, czy niepodana notatka oraz data ustawiają się domyślnie tak, jak trzeba.
def test_domyslne_wartosci_sesji():
    sesja = PomocniczaSesja(czas_minuty=45)
    assert sesja.czas_minuty == 45
    assert sesja.notatka == ""  # jeśli domyślnie masz None, zamień "" na None
    assert sesja.data == date.today() 

# --- TESTY KLASY KSIAZKA ---

# Test 1 (Stan początkowy): sprawdzamy, czy nowo utworzona książka ma przerobione == 0,
# pozostalo() równe całemu celowi oraz 0.0% ukończenia.
def test_ksiazka_stan_poczatkowy():
    ksiazka = Ksiazka(tytul="Taktyka dla zaawansowanych", jednostka="zadań", cel=200)
    assert ksiazka.tytul == "Taktyka dla zaawansowanych"
    assert ksiazka.jednostka == "zadań"
    assert ksiazka.cel == 200
    assert ksiazka.przerobione == 0
    assert ksiazka.pozostalo() == 200
    assert ksiazka.procent_ukonczenia() == 0.0      

# Test 2 (Błędny cel): sprawdzamy, czy cel równy 0 lub ujemny rzuca ValueError.
def test_ksiazka_bledny_cel_rzuca_blad():
    with pytest.raises(ValueError):
        Ksiazka(tytul="Test", jednostka="stron", cel=0)

    with pytest.raises(ValueError):
        Ksiazka(tytul="Test", jednostka="stron", cel=-10)

# Test 3 (Dodawanie progresu i "sufit"): sprawdzamy, czy dodaj_progres() poprawnie
# zwiększa przerobione, zmniejsza pozostalo() i liczy procenty, a po przekroczeniu
# celu zatrzymuje się dokładnie na 100% (dzięki min(self.cel, ...)).
def test_ksiazka_dodaj_progres_i_sufit():
    ksiazka = Ksiazka(tytul="Końcówki", jednostka="stron", cel=100)

    ksiazka.dodaj_progres(25)
    assert ksiazka.przerobione == 25
    assert ksiazka.pozostalo() == 75
    assert ksiazka.procent_ukonczenia() == 25.0

    # Przypadek brzegowy: dodajemy więcej, niż zostało do końca książki
    ksiazka.dodaj_progres(100)
    assert ksiazka.przerobione == 100
    assert ksiazka.pozostalo() == 0
    assert ksiazka.procent_ukonczenia() == 100.0

# Test 4 (Błędne dane w dodaj_progres): sprawdzamy, czy próba dodania 0
# lub ujemnej liczby stron/zadań rzuca ValueError.
def test_ksiazka_dodaj_progres_bledne_dane_rzuca_blad():
    ksiazka = Ksiazka(tytul="Końcówki", jednostka="stron", cel=100)

    with pytest.raises(ValueError):
        ksiazka.dodaj_progres(0)

    with pytest.raises(ValueError):
        ksiazka.dodaj_progres(-5)

# Test 5 (ustaw_progres - granice i błędy): sprawdzamy ustawienie konkretnej pozycji,
# wartości brzegowych (0 oraz cel) oraz czy wyjście poza zakres rzuca ValueError.
def test_ksiazka_ustaw_progres_i_granice():
    ksiazka = Ksiazka(tytul="Końcówki", jednostka="stron", cel=100)

    ksiazka.ustaw_progres(40)
    assert ksiazka.przerobione == 40

    # Wartości brzegowe (dozwolone)
    ksiazka.ustaw_progres(0)
    assert ksiazka.przerobione == 0

    ksiazka.ustaw_progres(100)
    assert ksiazka.przerobione == 100

    # Wyjście poza zakres (błędne dane)
    with pytest.raises(ValueError):
        ksiazka.ustaw_progres(-1)

    with pytest.raises(ValueError):
        ksiazka.ustaw_progres(101)

# Test 6 (Formatowanie __str__): sprawdzamy, czy tekstowa reprezentacja książki
# poprawnie składa tytuł, postęp (przerobione/cel), jednostkę i procent ukończenia.
def test_ksiazka_str():
    ksiazka = Ksiazka(tytul="Końcówki", jednostka="stron", cel=200)
    ksiazka.dodaj_progres(50)
    assert str(ksiazka) == "Końcówki: 50/200 stron (25.0%)"  

# --- TESTY KLASY DEBIUTY ---

# Test 1 (Poprawne utworzenie i normalizacja koloru): sprawdzamy, czy wielkie litery
# w kolorze są zamieniane na małe, czy zapisuje się wariant i czy kategoria() zwraca "Debiuty".
def test_debiuty_poprawne_utworzenie_i_normalizacja():
    sesja = Debiuty(czas_minuty=45, kolor="Biale", nazwa_wariantu="Obrona Sycylijska")
    assert sesja.kolor == "biale"
    assert sesja.nazwa_wariantu == "Obrona Sycylijska"
    assert sesja.kategoria() == "Debiuty"

# Test 2 (Błędny kolor): sprawdzamy, czy kolor inny niż "biale" lub "czarne"
# rzuca ValueError.
def test_debiuty_bledny_kolor_rzuca_blad():
    with pytest.raises(ValueError):
        Debiuty(czas_minuty=30, kolor="zielone", nazwa_wariantu="Gambit Królowej")

# Test 3 (Dziedziczenie z SesjaTreningowa): sprawdzamy, czy walidacja czasu
# z klasy bazowej działa w Debiutach oraz czy __str__ zawiera "Debiuty".
def test_debiuty_dziedziczenie_i_str():
    with pytest.raises(ValueError):
        Debiuty(czas_minuty=0, kolor="czarne", nazwa_wariantu="Obrona Francuska")

    sesja = Debiuty(czas_minuty=60, kolor="czarne", nazwa_wariantu="Obrona Francuska")
    tekst = str(sesja)
    assert "Debiuty" in tekst
    assert "60" in tekst


# --- TESTY KLASY ZADANIATAKTYKA ---

# Test 1 (Bez książki i kategoria): sprawdzamy, czy domyślnie ksiazka to None
# oraz czy kategoria() zwraca "Taktyka".
def test_zadania_taktyka_bez_ksiazki():
    sesja = ZadaniaTaktyka(czas_minuty=30)
    assert sesja.ksiazka is None
    assert sesja.kategoria() == "Taktyka"

# Test 2 (Z książką i __str__): sprawdzamy, czy sesja poprawnie przechowuje
# przekazany obiekt Ksiazka (kompozycja) oraz czy __str__ zawiera "Taktyka".
def test_zadania_taktyka_z_ksiazka():
    ksiazka = Ksiazka(tytul="1001 zadań", jednostka="zadań", cel=1001)
    sesja = ZadaniaTaktyka(czas_minuty=45, ksiazka=ksiazka)
    assert sesja.ksiazka is ksiazka
    assert "Taktyka" in str(sesja)                                                      


# --- TESTY KLASY ZADANIAGRAPOZYCYJNA ---

# Test 1 (Bez książki i kategoria): sprawdzamy, czy domyślnie ksiazka to None
# oraz czy kategoria() zwraca "Zadania gra pozycyjna".
def test_zadania_gra_pozycyjna_bez_ksiazki():
    sesja = ZadaniaGraPozycyjna(czas_minuty=40)
    assert sesja.ksiazka is None
    assert sesja.kategoria() == "Zadania gra pozycyjna"


# Test 2 (Z książką i __str__): sprawdzamy podpięcie obiektu Ksiazka (kompozycja)
# oraz czy __str__ zawiera "Zadania gra pozycyjna".
def test_zadania_gra_pozycyjna_z_ksiazka():
    ksiazka = Ksiazka(tytul="Strategia szachowa", jednostka="zadań", cel=150)
    sesja = ZadaniaGraPozycyjna(czas_minuty=50, ksiazka=ksiazka)
    assert sesja.ksiazka is ksiazka
    assert "Zadania gra pozycyjna" in str(sesja)


# --- TESTY KLASY ZADANIAKONCOWKI ---

# Test 1 (Bez książki i kategoria): sprawdzamy, czy domyślnie ksiazka to None
# oraz czy kategoria() zwraca "Końcówki".
def test_zadania_koncowki_bez_ksiazki():
    sesja = ZadaniaKoncowki(czas_minuty=35)
    assert sesja.ksiazka is None
    assert sesja.kategoria() == "Końcówki"


# Test 2 (Z książką i __str__): sprawdzamy podpięcie obiektu Ksiazka (kompozycja)
# oraz czy __str__ zawiera "Końcówki".
def test_zadania_koncowki_z_ksiazka():
    ksiazka = Ksiazka(tytul="100 końcówek", jednostka="zadań", cel=100)
    sesja = ZadaniaKoncowki(czas_minuty=60, ksiazka=ksiazka)
    assert sesja.ksiazka is ksiazka
    assert "Końcówki" in str(sesja)  


# --- TESTY KLASY PARTIESKOMENTOWANE ---

# Test 1 (Bez książki i kategoria): sprawdzamy, czy domyślnie ksiazka to None
# oraz czy kategoria() zwraca "Partie skomentowane".
def test_partie_skomentowane_bez_ksiazki():
    sesja = PartieSkomentowane(czas_minuty=45)
    assert sesja.ksiazka is None
    assert sesja.kategoria() == "Partie skomentowane"


# Test 2 (Z książką i __str__): sprawdzamy podpięcie obiektu Ksiazka (kompozycja)
# oraz czy __str__ zawiera "Partie skomentowane".
def test_partie_skomentowane_z_ksiazka():
    ksiazka = Ksiazka(tytul="Moje 60 pamiętnych partii", jednostka="stron", cel=300)
    sesja = PartieSkomentowane(czas_minuty=60, ksiazka=ksiazka)
    assert sesja.ksiazka is ksiazka
    assert "Partie skomentowane" in str(sesja)


# --- TESTY KLASY PARTIETRENINGOWE ---

# Test 1 (Kategoria i dziedziczenie): sprawdzamy, czy kategoria() zwraca
# "Partie treningowe" oraz czy poprawnie działa dziedziczone __str__.
def test_partie_treningowe_kategoria_i_str():
    sesja = PartieTreningowe(czas_minuty=90, notatka="Blitz 5+3")
    assert sesja.kategoria() == "Partie treningowe"
    assert sesja.czas_minuty == 90
    assert "Partie treningowe" in str(sesja)  

# --- TESTY KLASY TURNIEJ ---

# Test 1 (Wartości domyślne): sprawdzamy, czy brak daty ustawia dzisiejszą datę
# oraz czy notatka domyślnie jest pusta.
def test_turniej_wartosci_domyslne():
    turniej = Turniej(nazwa="Mistrzostwa Krakowa")
    assert turniej.nazwa == "Mistrzostwa Krakowa"
    assert turniej.data == date.today()
    assert turniej.notatka == ""


# Test 2 (Własne wartości): sprawdzamy poprawne zapisanie konkretnej daty i notatki.
def test_turniej_wlasne_wartosci():
    data_turnieju = date(2026, 10, 10)
    turniej = Turniej(
        nazwa="Turniej Klasyczny",
        data=data_turnieju,
        notatka="5/7 pkt",
    )
    assert turniej.nazwa == "Turniej Klasyczny"
    assert turniej.data == data_turnieju
    assert turniej.notatka == "5/7 pkt"            
