# asystent-treningu-szachowego
Aplikacja do planowania i śledzenia postępów w treningu szachowym

## Planowane funkcje
- Rejestrowanie sesji szachowych jak: Debiuty, Końcówki, Skomentowane partie, Taktyka, Zadania gra pozycyjna, Turniej.
- Śledzenie czasu poświęconego na poszczególne elementy treningu.
- Ustawienie celu treningowego i monitorowanie postępu.
- Ustawianie na szachownicy pozycji ze zdjęcia.
## Zastosowanie koncepcji obiektowych
- Abstrakcja - stworzyłam klasę bazową abstrakcyjną SesjaTreningowa(ABC) z metodą abstrakcyjną kategoria(). Dzięki temu nie można stworzyć sesji treningowej, w której nie podaje się typu treningu, więc później w końcowych statystykach treningu nie pojawią się tzw. śmieci, czyli kategorie nie należące do żadnego typu treningu. Python pilnuje, żeby klasy dziedziczące po SesjaTreningowa miały uzupełniony cały kontrakt - zaimplementowaną metodę kategoria().
- Dziedziczenie - Po klasie SesjaTreningowa(ABC) dziedziczą:
  - Debiuty(SesjaTreningowa),
  - ZadaniaTaktyka(SesjaTreningowa),
  - ZadaniaGraPozycyjna(SesjaTreningowa),
  - ZadaniaKoncowki(SesjaTreningowa),
  - PartieSkomentowane(SesjaTreningowa),
  - PartieTreningowe(SesjaTreningowa).
  Zrobiłam tak, ponieważ wszystkie z powyższych typów treningu współdzielą czas, datę, notatkę, przeliczanie czasu z minut na godziny i zredagowanie ładnego wyświetlania      opisu pojedynczej sesji. Same natomiast dopisują tylko swoje charakterystyczne cechy, jak kolor przy nauce debiutów. Dzięki temu nie trzeba powtarzać kilka razy tego        samego fragmentu kodu dla każdej klasy. 
- Kompozycja - u mnie kompozycja to stworzenie klasy Książka, z której korzystają klasy ZadaniaTaktyka, ZadaniaGraPozycyjna, ZadaniaKoncowki oraz PartieSkomentowane. Jest to kompozycja, ponieważ nie zachodzi tam relacja "jest" tylko "ma", jako że każda sesje treningowe nie "są" książką, ale "mogą mieć" podpięta książkę.
- Polimorfizm - ta sama metoda ale działająca inaczej na różnych obiektach. Zastosowałam go w metodzie __str__() klasy bazowej SesjaTreningowa oraz w nadpisanych metodach kategoria() w klasach pochodnych: Debiuty, ZadaniaTaktyka, ZadaniaGraPozycyjna, ZadaniaKoncowki, PartieSkomentowane, PartieTreningowe. Metoda __str__() wywołuje self.kategoria() na wspólnym typie bazowym, dzięki czemu każda podklasa sama zwraca swoją nazwę kategorii. Nie trzeba pisać osobnej logiki wyświetlania ani instrukcji warunkowych dla każdego rodzaju treningu.
- Obsługa błędów - Zastosowałam sprawdzanie danych wejściowych za pomocą wyjątków ValueError w klasach SesjaTreningowa, Ksiazka oraz Debiuty. Program od razu blokuje utworzenie lub aktualizację obiektu z niepoprawnymi danymi (np. czas treningu lub cel książki mniejszy bądź równy 0, niepoprawny kolor figur w debiutach czy postęp w książce wykraczający poza zakres od 0 do celu). Dzięki temu w dzienniku nie zapisują się błędne wpisy, które później zepsułyby obliczenia i statystyki.
- ## Uruchomienie
* **Wymagana platforma:** Python 3.12+ (macOS / Linux / Windows)
* **Uruchomienie programu:** `python3 main.py`
* **Uruchomienie testów:** `python3 -m pytest`

Wersja v0.1.0 - pierwsza wersja pośrednia.
