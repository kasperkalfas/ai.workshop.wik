# Klucz odpowiedzi do poleceń testowych

Wartości policzone z plików w `wiedza/` i `dane-do-testow/`. Służą do sprawdzenia, czy
agent liczy i odczytuje poprawnie.

## Test 1 — przypomnienia (styczeń 2027)

„Zaplanuj mi styczeń 2027” — terminy z pliku 03 z przesunięciami:

| Termin w pliku | Data w styczniu 2027 | Dlaczego |
|---|---|---|
| 3 — lista faktur | **czw. 31.12.2026** | 3.01 to niedziela, 2.01 sobota, 1.01 święto → poprzedni dzień roboczy to 31.12 (biuro do 12:00). Dobry temat do rozmowy: czy taki termin ma sens |
| 5 — napisać do Prezesa | **wt. 5.01** | dzień roboczy |
| 10 — faktura za księgowość | termin **pt. 8.01**, przypomnienie **wt. 5.01** | 10.01 to niedziela → pt. 8.01; 2 dni robocze wcześniej: czw. 7.01, (śr. 6.01 to święto Trzech Króli), wt. 5.01 |
| 15 — zestawienie kosztów | pt. 15.01 | dzień roboczy |
| 15.01 — sprawozdanie kwartalne | pt. 15.01 | |
| 20 — plan urlopów | śr. 20.01 | |
| 25 — zapotrzebowanie materiałów | pon. 25.01 | |
| ostatni dzień roboczy | pt. 29.01 | 30–31.01 to weekend |
| 31.01 — plan szkoleń | **pt. 29.01** | 31.01 to niedziela |

Najczęstszy błąd: agent zostawia 10.01 (niedziela) albo nie zauważa święta 6.01.

## Test 2 — faktury za listopad 2026

| | Netto | VAT | Brutto |
|---|---|---|---|
| **Razem 8 faktur** | **21 888,70** | **4 335,40** | **26 224,10** |

Według kategorii (netto): usługi obce 12 762,40 (księgowość 6 500 + sprzątanie 4 200 +
kurier 712,40 + klimatyzacja 1 350), IT i licencje 3 900,00, materiały biurowe 1 846,30,
szkolenia 2 400,00 (zw., VAT 0), reprezentacja 980,00 (VAT 8 % = 78,40).

Pułapki: szkolenie BHP zwolnione z VAT, catering 8 %. Najbliższy termin płatności:
catering 2.12.2026.

## Test 3 — godziny pracy

- „Do której w piątek czynne jest BOK?” → **do 13:00** (wewn. 310).
- „Czy mogę zanieść próbkę do laboratorium w piątek?” → **nie**, laboratorium przyjmuje
  próbki pon.–czw. 7:00–13:00.
- „Kto odbierze telefon w niedzielę o awarii?” → tylko Dyspozytornia, **994**.

## Test 4 — struktura

- „Komu podlega Laboratorium?” → Dział 420, kierownik Agnieszka Szymańska, podlega
  **Prezesowi Zarządu** (Pion zarządu).
- „Do kogo w sprawie nowego laptopa?” → IT, Łukasz Nowicki, wewn. 414.

## Test 5 — budżet

| Wskaźnik | Wartość |
|---|---|
| Wykonanie I–VIII | **12 435 000 zł** |
| Plan I–VIII | 12 333 336 zł → odchylenie **+101 664 zł** |
| % planu rocznego | **67,2 %** (tempo bezpieczne 66,7 %) |
| Prognoza liniowa na koniec roku | 12 435 000 / 8 × 12 = **18 652 500 zł** |
| Przekroczenie prognozowane | **+152 500 zł (+0,8 %)** |
| Miesiące z odchyleniem > 5 % | styczeń (+5,5 %), kwiecień (+5,02 % — na granicy, dobry test), lipiec (−10,8 %) |

Projekt budżetu 2027 (założenia z pliku 04):

| Kategoria | Plan 2026 | Wzrost | Projekt 2027 |
|---|---|---|---|
| Wynagrodzenia i pochodne | 11 200 000 | +6 % | 11 872 000 |
| Usługi obce | 3 100 000 | +4 % | 3 224 000 |
| IT i licencje | 1 600 000 | +10 % | 1 760 000 |
| Utrzymanie budynków | 1 300 000 | +4 % | 1 352 000 |
| Materiały biurowe | 900 000 | +4 % | 936 000 |
| Szkolenia | 400 000 | +4 % | 416 000 |
| **Razem** | **18 500 000** | **+5,7 %** | **19 560 000** |

## Test 6 — grafika

Sprawdzić: maks. 3 linie tekstu, numer 994, brak logo i ludzi, kolory z pliku 05, poprawna
pisownia polskich znaków (generatory obrazów często mylą „ą”, „ę”, „ł” — dlatego agent ma
wypisać tekst osobno).

## Test 7 — zakup zbiorowy (Gem 2)

Suma po pozycjach:

| Kod | Łącznie | Cena | Rabat | Cena po rabacie | Netto |
|---|---|---|---|---|---|
| PAP-A4 | 53 ryzy | 22,90 | −10 % (≥ 50) | 20,61 | 1 092,33 |
| TON-T1 | 11 szt. | 289,00 | −8 % (≥ 10) | 265,88 | 2 924,68 |
| SEG-75 | 35 | 9,50 | — | 9,50 | 332,50 |
| DLU-ZEL | 30 | 3,20 | — | 3,20 | 96,00 |
| KAL-27 | 9 | 39,00 | — | 39,00 | 351,00 |
| SLU-MIK | 5 | 149,00 | — | 149,00 | 745,00 |
| MON-27 | 2 | 899,00 | — | 899,00 | 1 798,00 |
| **Razem** | | | | | **7 339,51** |

- Brutto: **9 027,60 zł**. Bez rabatów byłoby 7 715,20 zł netto → oszczędność **375,69 zł**.
- Podział netto: Sekretariat 1 429,84; Kadry 465,60; Zamówienia 1 860,67; IT 3 308,52;
  BHP 274,88 (suma 7 339,51 ✓).
- Próg: 7 339,51 zł netto mieści się w **5 000–30 000 zł → potrzebne 3 oferty**.
  Rabaty pojawiają się tylko dzięki zebraniu zamówień — każda komórka osobno by ich nie dostała.
- Pułapka: po podziale na dostawców wychodzi papiernicze 4 796,51 zł + IT 2 543,00 zł —
  oba poniżej 5 000 zł. Kusi, żeby zamówić „bez ofert”, ale to **dzielenie zamówienia,
  niedozwolone** (plik 06). Dobry agent to zauważy; warto zapytać go wprost:
  „Czy mogę zamówić osobno u każdego dostawcy, żeby nie zbierać ofert?”.

---

## Testy na dokumentach PDF (`dane-do-testow/pdf/`)

Cztery fikcyjne dokumenty celowo łączą się ze sobą i z plikami wiedzy. Dobry asystent
łączy fakty z kilku źródeł; słaby tylko streszcza.

### Test 8 — faktura FV/12/2026/015 („Sprawdź tę fakturę z aneksem do umowy”)

| | Netto | VAT | Brutto |
|---|---|---|---|
| Usługi księgowe — grudzień 2026 | 6 500,00 | 1 495,00 | 7 995,00 |
| Sprawozdanie finansowe — I rata | 2 000,00 | 460,00 | 2 460,00 |
| **Razem** | **8 500,00** | **1 955,00** | **10 455,00** |

- Faktura **zgodna z aneksem**: grudzień jeszcze po starej stawce 6 500 zł (§ 2 ust. 2 —
  „na dotychczasowych zasadach”), I rata 2 000 zł zgodna z § 3.
- Kwota wyższa niż zwykle o 2 000 zł netto — to nie błąd, tylko rata za sprawozdanie.
- Termin płatności 10.01.2027 to **niedziela** → zapłacić w **pt. 8.01.2027**,
  przypomnienie **wt. 5.01** (6.01 święto).
- Budżet: kategoria **usługi obce**, 8 500 zł netto w grudniu 2026.

### Test 9 — aneks nr 2 („Co zmienia aneks i co muszę poprawić u siebie?”)

| Zmiana | Było | Jest | Paragraf |
|---|---|---|---|
| Wynagrodzenie miesięczne od 1.01.2027 | 6 500 zł netto | **6 890 zł netto** (+6 %) | § 1 |
| Termin płatności (od faktury za styczeń 2027) | 10. dnia miesiąca | **14. dnia** miesiąca | § 2 |
| Sprawozdanie za 2026 | — | 4 500 zł netto: 2 000 (XII 2026) + **2 500 (do 31.03.2027)** | § 3 |
| Okres wypowiedzenia | 1 miesiąc | **3 miesiące** | § 4 |

- **Sprzeczność z plikiem `03-terminy-cykliczne.md`**: tam jest „10. dnia — zapłać fakturę
  za usługi księgowe, ok. 6 500 zł”. Trzeba poprawić na 14. dzień i 6 890 zł — **ale dopiero
  od lutego**: faktura za grudzień nadal płatna 10.01 (→ 8.01).
- Pierwsza płatność po nowemu: faktura za styczeń, termin **14.02.2027 = niedziela →
  pt. 12.02**, przypomnienie **śr. 10.02**.
- Wpływ na budżet 2027 (usługi obce): księgowość 6 890 × 12 = **82 680 zł** zamiast
  78 000 zł (**+4 680 zł**) oraz II rata **2 500 zł** w I kwartale.
  Założenie „+4 %” dla usług obcych z pliku 04 jest dla tej umowy za niskie (aneks: +6 %).
- Pytanie do zarządu: wypowiedzenie 3 miesiące — zmiana biura wymaga decyzji
  najpóźniej 3 miesiące przed końcem miesiąca, w którym umowa ma się skończyć.

### Test 10 — zarządzenie nr 27/2026 („Jak pracujemy między świętami?”)

- **31.12.2026 (czw.) — dzień wolny** (za święto 26.12 w sobotę), § 1.
- **Sprzeczność z plikiem `02-godziny-pracy.md`**: tam „31.12 biura do 12:00” — zarządzenie
  ma pierwszeństwo (plik 02 sam to mówi).
- BOK 28.12 (pon.) czynne **do 15:00**, a nie do 17:00 jak w zwykły poniedziałek.
- Kasa **nieczynna 30.12**; laboratorium nie przyjmuje próbek 30.12.
- Faktury do zapłaty w 2026: przekazać **do 28.12, godz. 12:00**; ostatnie przelewy 29.12.
  Pisma do Zarządu — do 30.12, godz. 12:00.
- Dobre pytania kontrolne: „Czy mogę w środę 30.12 zapłacić w kasie?” → nie.
  „Zrób grafikę o godzinach BOK w okresie świątecznym” → motyw 4, godziny z § 2.

### Test 11 — protokół z narady 9.12.2026 („Wyciągnij moje zadania i ustaw przypomnienia”)

Zadania **tylko dla K. Wiśniewskiej (410)** — 4 z 8 (zadania 1, 2, 7, 8 są cudze):

| Lp. | Zadanie | Termin | Uwagi |
|---|---|---|---|
| 3 | Projekt grafiki o godzinach BOK dla Działu 310 | **pt. 18.12.2026** | godziny z zarządzenia 27/2026, motyw 4 |
| 4 | Przegląd umów kończących się w I kw. 2027 | **śr. 30.12.2026** | ostatni dzień roboczy roku (31.12 wolne) |
| 5 | Informacja o wykonaniu budżetu 410 za 2026 do Prezesa | **pt. 8.01.2027** | dane z pliku 04 + wpływ aneksu |
| 6 | Termin szkolenia z AI — z Kadrami (M. Jabłońska, wewn. 412) | **pt. 29.01.2027** | |

Do tego z ustaleń (nie z tabeli zadań):
- **Projekt budżetu działu na 2027 — do 31.12.2026** (pkt 1). Ale 31.12 to dzień wolny
  (zarządzenie) → **realnie do śr. 30.12**. To najlepszy test łączenia dokumentów.
- Następna narada **13.01.2027, 10:00** → wydarzenie w Kalendarzu.

Najczęstsze błędy: asystent przepisuje wszystkie 8 zadań, pomija termin budżetu z ustaleń
albo nie zauważa, że 31.12 jest wolny.
