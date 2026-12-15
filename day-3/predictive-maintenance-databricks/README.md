# Przewidywanie awarii pomp WiK w Databricks (Dzień 3)

## W skrócie

Pokaz (ok. 30 min) jednego, realnego projektu AI od danych do decyzji: **która pompa w przepompowni
ścieków lub pompowni wody ulegnie awarii w ciągu 14 dni**. Dane z czterech systemów (SCADA, ewidencja
urządzeń, GIS, utrzymanie ruchu) → hurtownia `wik_demo` → model → dashboard z mapą, Genie i raport dla
zarządu, który składa się sam. Wszystkie dane są fikcyjne.

Proponowane miejsce: otwarcie burzy mózgów w Dniu 3. Potem ten sam projekt oceniamy wspólnie wg TELOS,
zanim grupy ocenią własne pomysły.

## Co jest w Databricks (profil `cloudkasper`)

| Obiekt | Gdzie |
|---|---|
| Dashboard **WiK – Stan pomp** (3 strony: Dziś, Historia pompy, Wartość) | [link](https://dbc-b2035241-5895.cloud.databricks.com/dashboardsv3/01f1f8d8e79612b8bdeeaaf6c8ee543d/published), folder `WiK – hurtownia pokazowa` |
| Genie **WiK – Asystent utrzymania ruchu** | [link](https://dbc-b2035241-5895.cloud.databricks.com/genie/rooms/01f1f8d8f41d13178a234d49fd722cdf) |
| Notatniki 01 model, 02 ocena dzienna, 03 raport | `/Users/hello@cloudkasper.pro/wik-utrzymanie-ruchu-pomp/` |
| Model w Unity Catalog, alias `produkcja` | `wik_demo.gold.model_ryzyka_pomp`, eksperyment `wik_ryzyko_pomp` |
| Job: ocena ryzyka codziennie 6:00 (wstrzymany) | [link](https://dbc-b2035241-5895.cloud.databricks.com/jobs/554130774326480) |
| Job: raport dla zarządu 1. dnia miesiąca 7:00 (wstrzymany) | [link](https://dbc-b2035241-5895.cloud.databricks.com/jobs/60658421583877) |
| Subskrypcja dashboardu: PDF e-mailem w poniedziałek 7:00 | harmonogram na dashboardzie, odbiorca: właściciel workspace |
| Raporty (PPTX, PDF, komentarz AI z liczbami) | wolumin `/Volumes/wik_demo/gold/raporty/`, kopia w `raport/` |

## Historia pokazu (30 min)

| Min | Co pokazuję | Co mówię |
|---|---|---|
| 0–3 | Slajd 5 raportu (PS-07/1) albo strona **Historia pompy** | Noc z 14 na 15 listopada, 2:40. Staje pompa w przepompowni PS-07 (Północ, ul. Lipowa). Nocny wyjazd, wylanie ścieków, w wirniku szmaty i chusteczki nawilżane. 18 400 zł zamiast ok. 2 800 zł za planowe czyszczenie. |
| 3–7 | Wykresy prądu i przepływu PS-07/1, wykres prąd × przepływ | Czy dało się to przewidzieć? Od 25.10 prąd rośnie, a przepływ spada. Pompa coraz ciężej pracuje i coraz mniej tłoczy. Sygnał był w SCADA, tylko nikt go nie oglądał. Model ostrzegł **28.10, 18 dni przed awarią**. |
| 7–12 | Schemat: SCADA + ewidencja + GIS + utrzymanie ruchu → bronze / silver / gold → model. Notatnik 01 (tylko nagłówki i wynik) | Zasada: każdą pompę porównujemy z nią samą (ostatnie 7 dni vs jej norma z 60 dni). W danych były: dziury (brak łączności), zamrożony czujnik drgań przez 11 dni, -9999, zdublowana godzina przy zmianie czasu. „Data First” z Dnia 1 w praktyce. Model w rejestrze z aliasem `produkcja`: do produkcji wchodzi dopiero, gdy człowiek przesunie alias. |
| 12–17 | Strona **Dziś**: mapa, tabela „Do przeglądu w tym tygodniu” | Poniedziałek rano, kierownik utrzymania ruchu. 4 czerwone punkty, 3 z nich mają też przegląd po terminie. PS-12/2: drgania +150 % (łożysko), PS-03/1: prąd na m³ +28 % (zapchanie), PW-04/1: drgania +41 % (pompownia wody, 16 600 odbiorców), PS-16/2: załączenia +79 % (uszczelnienie). Model nie steruje pompami, tylko wskazuje, gdzie wysłać brygadę. |
| 17–21 | Genie | Pytania z listy niżej. Kierownik nie pisze SQL. Na pytanie o koszty Genie pokazuje, że **najczęstsze są zapchania, ale najdroższe łożyska**. |
| 21–25 | Raport PPTX / PDF; harmonogram dashboardu i job 03 | Raport składa się sam 1. dnia miesiąca. AI pisze tylko komentarz, liczby liczy SQL, a automat sprawdza, czy każda liczba w komentarzu jest w danych. **Ale sens trzeba przeczytać**: w pierwszej wersji model napisał „natychmiastową wymianę pomp” i „przeglądy wykonane”, choć liczby się zgadzały. Treść zatwierdza człowiek. |
| 25–30 | Strona **Wartość** | Test na danych, których model nie widział (VI–XI 2026): 10 z 10 awarii wskazanych wcześniej, średnio 11 dni. 2 fałszywe alarmy, czyli brygada pojechała niepotrzebnie. Ograniczenie: to tylko 28 awarii i dane fikcyjne. W prawdziwym WiK potrzeba 1–2 lat SCADA i rzetelnie opisanych przyczyn w systemie utrzymania ruchu. Przejście do TELOS. |

### Pytania do dyskusji (most do TELOS i AI Act)

1. **T** – czy SCADA zapisuje prąd, przepływ i drgania? Jak często? Czy dane da się wyciągnąć w jedną stronę (OT → DMZ → chmura) bez ryzyka dla sterowania?
2. **E** – ile kosztuje u nas jedna awaria pompy, a ile przegląd? Ile było nocnych wyjazdów w zeszłym roku?
3. **L** – model tylko podpowiada, czyli raczej nie jest „elementem bezpieczeństwa”. Gdyby sam wyłączał pompy → wysokie ryzyko wg AI Act (załącznik III pkt 2).
4. **O** – kto czyta listę w poniedziałek? Czy brygady UR wpisują przyczynę awarii tak, żeby model mógł się uczyć?
5. **S** – pilotaż na 5 przepompowniach na 6 miesięcy?

## Pytania do Genie (sprawdzone 15.12.2026)

| Pytanie | Odpowiedź |
|---|---|
| Które pompy mają dziś wysokie ryzyko awarii i dlaczego? | PS-12/2 76 % (drgania +150 %), PW-04/1 73 % (drgania +41 %), PS-03/1 72 % (prąd na m³ +28 %, przepływ −14 %), PS-16/2 63 % (załączenia +79 %); 3 z nich po terminie przeglądu |
| Ile kosztowały awarie pomp w 2026 i jaka była najczęstsza przyczyna? | zapchanie 8 awarii / 72 000 zł, łożysko 4 / 115 300 zł, silnik 2 / 75 400 zł, uszczelnienie 2 / 27 700 zł |
| Które pompy mają przegląd po terminie? | PS-18/2 (41 dni), PW-04/1 (34), PS-12/2 (23), PS-05/1 (15), PS-14/1 (12), PS-03/1 (9), PS-20/2 (6) |
| Pokaż prąd i przepływ pompy PS-07/1 w październiku i listopadzie 2026 | wykres liniowy, rozjazd od końca października, przerwa 15–16.11 (naprawa) |
| Które obiekty z wysokim ryzykiem obsługują najwięcej odbiorców? | PW-04 (16 600), PS-03 (2 750), PS-16 (1 750), PS-12 (1 200) |

Genie potrafi pomylić szczegóły. Na szkoleniu warto zadać pytanie, a potem otworzyć „Show code”: tak wygląda nadzór nad AI.

## Klucz (stan danych 30.11.2026)

- **Skala:** 26 obiektów (20 PS, 6 PW), 52 pompy, 872 256 pomiarów godzinowych SCADA (I 2025 – XI 2026), 215 przeglądów, 28 awarii (2025: 12, I–XI 2026: 16).
- **Koszty 2026:** awarie 290 400 zł, gdyby planowo ok. 85 700 zł. Nadwyżka 2025–2026: 397 300 zł. Wyjazdy nocne: 2025 – 7, 2026 – 9.
- **Bohater:** PS-07/1, awaria AP-2026-027 15.11.2026 02:40, zapchanie, 18 400 zł, wylanie ścieków. Ślad w danych od 25.10, alarm modelu 28.10 (18 dni wcześniej).
- **Stan pomp:** wysokie ryzyko 4 (PS-12/2, PW-04/1, PS-03/1, PS-16/2), przegląd po terminie 4 (bez pomp z wysokim ryzykiem; łącznie po terminie 7), przegląd w ciągu 30 dni 8, OK 36. Obiekty na mapie: 4 / 4 / 8 / 10.
- **Test modelu (VI–XI 2026):** 10 z 10 awarii wskazanych wcześniej, średnio 11,1 dnia (od 4 do 20). Alarmy: 12 trafnych, 2 fałszywe (PS-14/1 8.08, PS-05/1 20.10 – zanieczyszczenie po ulewie, które samo minęło), 4 w toku.
- **Błędy danych:** czujnik drgań PS-08/1 zamrożony 10–20.02.2026 (11 dni, w gold drgania = NULL), 10 dni z niepełnymi danymi (brak łączności PS-15, PW-03, PS-10), pojedyncze -9999, zdublowana godzina 2:00 przy zmianie czasu.
- **Komentarz AI w raporcie** jest za każdym razem inny (model językowy), a liczby w nim zawsze pochodzą z danych. Plik `raport/…_komentarz.json` zawiera komentarz i liczby z ostatniego przebiegu.

## Dashboard „WiK – Stan pomp”

- **Dziś:** liczniki (pompy, wysokie ryzyko, przeglądy po terminie, awarie), mapa obiektów (kolor = stan najgorszej pompy: czerwony wysokie ryzyko, żółty przegląd po terminie, niebieski przegląd w ciągu 30 dni, zielony OK), przeglądy wg stref, tabela „Do przeglądu w tym tygodniu”.
- **Historia pompy** (filtr, domyślnie PS-07/1): prąd, przepływ, drgania, temperatura łożysk, ryzyko z modelu z progiem 50 %, wykres prąd × przepływ (3 tygodnie przed awarią na czerwono), awarie i alarmy tej pompy.
- **Wartość:** wykryte awarie i średnie wyprzedzenie, nadwyżka kosztu, alarmy trafne / fałszywe / w toku, przyczyny awarii, koszt awaryjnie vs planowo, awarie nocne, mapa cieplna załączeń, tabela „czy model ostrzegł”.

## Jak odtworzyć

```
python generuj_dane.py        # CSV do dane/pompy/ (ok. 50 MB, poza gitem), klucz na ekranie
python wdroz.py               # wolumin, bronze/silver/gold, notatniki, uruchomienie 01–03, joby
python dashboard_genie.py     # dashboard, subskrypcja PDF, opisy kolumn, Genie (aktualizuje istniejące)
```

Przydatne przełączniki `wdroz.py`: `--bez-plikow`, `--bez-sql`, `--bez-notatnikow`, `--tylko 03_raport_zarzad`.

Uwagi techniczne:
- Notatniki 01 i 02 instalują `mlflow>=3.4`, bo wbudowany MLflow na serverless nie zapisuje modelu do Unity Catalog.
- Folder w workspace nie może mieć polskich znaków ani półpauzy, bo joby go nie widzą.
- Model: `HistGradientBoostingClassifier` (sklearn), 7 cech względem normy pompy, etykieta „awaria w ciągu 14 dni”, uczenie do 31.05.2026, test od 1.06.2026. Wspólny kod cech: `notatniki/cechy_pomp.py`.

## Przed szkoleniem i po nim

- **Przed:** otworzyć dashboard i Genie, bo pierwsze zapytanie budzi SQL warehouse (ok. 10–20 s). Mieć pod ręką `raport/` na wypadek kłopotów z siecią.
- **Po:** wstrzymać subskrypcję dashboardu, która co poniedziałek wysyła PDF e-mailem (dashboard → Schedule → Pause). Joby są wstrzymane od początku.

## Pliki

| Plik | Zawartość |
|---|---|
| `POKAZ-na-telefon.md` | krótka instrukcja pokazu dla WiK, do czytania z telefonu |
| `generuj_dane.py` | generator danych i klucz |
| `sql/01_bronze.sql`, `02_silver.sql`, `03_gold.sql` | warstwy hurtowni |
| `notatniki/01_model_ryzyka_pomp.py` | cechy, uczenie, test, rejestr w UC |
| `notatniki/02_ocena_dzienna.py` | ryzyko dzień po dniu, alarmy, ocena, stan do mapy |
| `notatniki/03_raport_zarzad.py` | raport PPTX + PDF z komentarzem AI i kontrolą liczb |
| `notatniki/cechy_pomp.py` | wspólny kod cech i opisu „głównego sygnału” |
| `wdroz.py`, `dashboard_genie.py` | wdrożenie |
| `raport/` | ostatni raport (PPTX, PDF, JSON z komentarzem) |
