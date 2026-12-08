# TerraScore – design

## 1. Cel v1
Co godzinę pobierać pomiary PM10 z wybranych stacji GIOŚ, zapisywać je bez duplikatów i pokazywać w terminalu.
Pierwszy krok: pobranie danych z API, zapis do pliku JSON i wypisanie w terminalu. Baza danych przychodzi w etapie 2.

## 2. Poza zakresem v1
- prognoza PM10
- wykresy, średnie dobowe, alerty na Discorda
- ocena okolicy (hałas, zieleń, mapa)
- własny czujnik ESP32
- API we FastAPI (etap 4)

## 3. Przepływ danych
GIOŚ API → klient HTTP (httpx, retry z limitem) → parsowanie i walidacja → zapis (teraz plik JSON, potem baza) → wyświetlenie w terminalu

Granica: klient zwraca gotowe obiekty pomiarów, a kod zapisu nie wie, skąd przyszły.
Dzięki temu nowe źródło (np. ESP32) nie wymaga zmian w zapisie.

## 4. Źródło danych: GIOŚ
- Base URL: https://api.gios.gov.pl/pjp-api/v1/rest
- Stacje: /station/findAll (paginacja: page od 0, size, w odpowiedzi total pages)
- Czujniki stacji: do uzupełnienia z dokumentacji
- Pomiary czujnika: do uzupełnienia z dokumentacji
- Obszar startowy: Bielsko-Biała (TERYT powiatu 2461, gminy 2461011); to przykład, właściwe ID stacji i czujnika są w .env

## 5. Decyzje

### D1: Układ src layout, start przez `python -m terrascore`
- Data: 2026-12-08
- Kontekst: trzeba wybrać, gdzie leży kod i jak się go uruchamia.
- Decyzja: kod w `src/terrascore/`, punkt wejścia w `__main__.py`. Wszystko, co nie jest kodem aplikacji (`docs/`, `tests/`, `scripts/`), leży obok `src/`.
- Odrzucone: kod w katalogu głównym repo; wtedy testy mogą przypadkiem importować pliki z dysku zamiast zainstalowanej paczki i nie wychwycą błędów pakowania.
- Konsekwencje: trzeba zainstalować projekt (`pip install -e .`), żeby importy działały.

### D2: httpx zamiast requests
- Data: 2026-12-08
- Kontekst: potrzebny klient HTTP do API GIOŚ.
- Decyzja: httpx.
- Odrzucone: requests; brak async i brak domyślnego timeoutu.
- Konsekwencje: ten sam klient pasuje do FastAPI (TestClient, async) i pozwala testować bez internetu (MockTransport).

### D3: konfiguracja w `.env` przez pydantic-settings
- Data: 2026-12-08
- Kontekst: adres API, ID stacji i czujników zmieniają się między miastami i środowiskami.
- Decyzja: wartości w `.env`, wczytywane i walidowane przez pydantic-settings; `.env` w `.gitignore`, w repo tylko `.env.example`.
- Odrzucone: wartości wpisane w kod; zmiana miasta wymaga zmiany kodu, a sekrety trafiają do Gita.
- Konsekwencje: zły lub brakujący wpis wywala program przy starcie, a nie w połowie działania.

