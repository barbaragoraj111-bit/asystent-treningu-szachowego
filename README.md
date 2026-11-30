# asystent-treningu-szachowego
Aplikacja do planowania i śledzenia postępów w treningu szachowym

## Planowane funkcje
- Rejestrowanie sesji szachowych jak: Debiuty, Końcówki, Skomentowane partie, Taktyka, Zadania gra pozycyjna, Turniej.
- Śledzenie czasu poświęconego na poszczególne elementy treningu.
- Ustawienie celu treningowego i monitorowanie postępu.
- Ustawianie na szachownicy pozycji ze zdjęcia.
## Zastosowanie koncepcji obiektowych
- Abstrakcja - stworzyłam klasę bazową abstrakcyjną SesjaTreningowa(ABC) z metodą abstrakcyjną kategoria(). Dzięki temu nie można stworzyć sesji treningowej, w której nie podaje się typu treningu, więc później w końcowych statystykach treningu nie pojawią się tzw. śmieci, czyli kategorie nie należące do żadnego typu treningu. Python pilnuje, żeby klasy dziedziczące po SesjaTreningowa miały uzupełniony cały kontrakt - zaimplementowaną metodę kategoria().
