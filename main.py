from datetime import date
from szkielet_klas import Debiuty, Ksiazka, ZadaniaTaktyka


def main():
    ksiazka = Ksiazka("Chess School 3", "zadania", 300)
    ksiazka.dodaj_progres(25)

    sesja1 = Debiuty(45, "biale", "Partia hiszpańska", data=date.today())
    sesja2 = ZadaniaTaktyka(45, ksiazka=ksiazka, data=date.today())

    print("=== Asystent Treningu Szachowego ===")
    print(sesja1)
    print(sesja2)
    print(f"Postęp książki: {ksiazka}")


if __name__ == "__main__":
    main()