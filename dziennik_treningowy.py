from datetime import date
from szkielet_klas import SesjaTreningowa, Turniej, Ksiazka

class DziennikTreningowy:
    def __init__(self, dzienny_cel_minuty: int = 90):
        if dzienny_cel_minuty <= 0:
            raise ValueError("Dzienny cel minut musi być większy od 0.")
        self.dzienny_cel_minuty = dzienny_cel_minuty
        self.sesje = []
        self.turnieje = []
        self.ksiazki = []

    def ustaw_dzienny_cel(self, minuty: int) -> None:
        if minuty <= 0:
            raise ValueError("Dzienny cel minut musi być większy od 0.")
        self.dzienny_cel_minuty = minuty

    def dodaj_sesje(self, sesja: SesjaTreningowa) -> None:
        self.sesje.append(sesja)

    def dodaj_turniej(self, turniej: Turniej) -> None:
        self.turnieje.append(turniej)

    def dodaj_ksiazke(self, ksiazka: Ksiazka) -> None:
        self.ksiazki.append(ksiazka)

    def czas_w_dniu(self, dzien: date) -> int:
        laczny_czas = 0
        for sesja in self.sesje:
            if sesja.data == dzien:
                laczny_czas += sesja.czas_minuty
        for turniej in self.turnieje:
            if turniej.data == dzien:
                laczny_czas += self.dzienny_cel_minuty
        return laczny_czas

    def czy_dzien_zaliczony(self, dzien: date) -> bool:
        return self.czas_w_dniu(dzien) >= self.dzienny_cel_minuty

    def podsumowanie_miesieczne(self, rok: int, miesiac: int) -> dict:
        if miesiac < 1 or miesiac > 12:
            raise ValueError("Miesiąc musi być między 1 a 12.")
        laczny_czas = 0
        liczba_sesji = 0
        liczba_turniejow = 0
        kategorie_czas = {} 

        for sesja in self.sesje:
            if sesja.data.year == rok and sesja.data.month == miesiac:
                liczba_sesji += 1
                laczny_czas += sesja.czas_minuty
                kat = sesja.kategoria()
                kategorie_czas[kat] = kategorie_czas.get(kat, 0) + sesja.czas_minuty

        for turniej in self.turnieje:
            if turniej.data.year == rok and turniej.data.month == miesiac:
                liczba_turniejow += 1
                laczny_czas += self.dzienny_cel_minuty
                kategorie_czas["Turnieje"] = (
                    kategorie_czas.get("Turnieje", 0) + self.dzienny_cel_minuty
                )

        return {
            "laczny_czas_minuty": laczny_czas,
            "liczba_sesji": liczba_sesji,
            "liczba_turniejow": liczba_turniejow,
            "wedlug_kategorii": kategorie_czas,
        }


    def podsumowanie_roczne(self, rok: int) -> dict:
        laczny_czas = 0
        liczba_sesji = 0
        liczba_turniejow = 0
        kategorie_czas = {}

        for sesja in self.sesje:
            if sesja.data.year == rok:
                liczba_sesji += 1
                laczny_czas += sesja.czas_minuty
                kat = sesja.kategoria()
                kategorie_czas[kat] = kategorie_czas.get(kat, 0) + sesja.czas_minuty

        for turniej in self.turnieje:
            if turniej.data.year == rok:
                liczba_turniejow += 1
                laczny_czas += self.dzienny_cel_minuty
                kategorie_czas["Turnieje"] = (
                    kategorie_czas.get("Turnieje", 0) + self.dzienny_cel_minuty
                )

        return {
            "laczny_czas_minuty": laczny_czas,
            "liczba_sesji": liczba_sesji,
            "liczba_turniejow": liczba_turniejow,
            "wedlug_kategorii": kategorie_czas,
        }
    def ksiazki_ukonczone(self) -> list[Ksiazka]:
        ukonczone = []
        for ksiazka in self.ksiazki:
            if ksiazka.pozostalo() == 0:
                ukonczone.append(ksiazka)
        return ukonczone