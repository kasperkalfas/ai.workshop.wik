# Zadanie 2, kroki 4–5: harmonogram wdrożenia, ryzyka i lista kontrolna

**Dotyczy:** zaleceń A–G z `Zad2_krok3_zalecenia.md` (przeniesienie części kosztów abonamentu do cen za 1 m³).
**Stan na:** 16.12.2026.

---

# Krok 4. Harmonogram wdrożenia

## Daty, od których zależy harmonogram

| Pozycja | Data | Źródło |
|---|---|---|
| Złożenie wniosków taryfowych | 24–25.11.2026 | wnioski w folderach obszarów |
| Wejście taryfy według modelu | **01.03.2027** | `Terminy`: 120 dni od planowanego złożenia 01.11.2026 |
| 120 dni od faktycznego złożenia | ok. **24–25.03.2027** | jeśli liczyć tak samo jak w modelu |
| Rok 1 / 2 / 3 taryfy (model) | III 2027 – II 2028 / III 2028 – II 2029 / III 2029 – II 2030 | `Terminy` |
| Okres danych bazowych | VIII 2025 – VII 2026 | `Terminy`, `Koszty.xlsx` |

**Wniosek:** faktyczna data wejścia taryfy prawdopodobnie przesunie się z 01.03.2027 na koniec marca lub kwiecień 2027. Harmonogram jest ułożony tak, żeby system był gotowy **do 28.02.2027**, a start produkcyjny następował **od pierwszego dnia obowiązywania nowych cen**, niezależnie od tej daty.

## Etapy

| Etap | Termin | Zakres | Zalecenia | Odpowiedzialni | Rezultat |
|---|---|---|---|---|---|
| **0. Decyzje** | XII 2026 – 15.01.2027 | Odpowiedzi na pytania otwarte: konto przeciwstawne 503-4x-00000, wolne numery 72144/72244, odczyty spoza Aglomeracji Opole (B10), zakres robocizny OiM w kluczu 531-53 (B9), wariant C1 lub C2 | A, B9, B10, C | Główny Księgowy, Kontroling, Zarząd | Notatka decyzyjna |
| **1. Polityka rachunkowości** | do 31.01.2027 | Zmiana zakładowego planu kont (nowe analityki, opis kluczy, zasady przeksięgowania) uchwałą lub zarządzeniem; informacja dla biegłego rewidenta | A, B, C | Główny Księgowy, Zarząd | Zaktualizowana polityka rachunkowości z mocą od dnia wejścia taryfy |
| **2. Konfiguracja ERP** | 15.01 – 15.02.2027 | Konta 72144/72244; parametr kluczy na rok taryfowy; automat przeksięgowania na koniec miesiąca (krok 3 i 4 w `Wzór_księgowań`); nowy klucz rozliczenia 531-53 | A2–A5, B1–B9, C1 | IT/ERP, Księgowość | Konfiguracja na środowisku testowym |
| **3. Przebieg próbny (równoległy)** | 15.02.2027 – wejście taryfy | Przeksięgowanie testowe na danych XII 2026 – II 2027 w kopii lub jako raport „w cieniu”. Porównanie z symulacją z kroku 2 (`Symulacja_2025_26`) i z modelem | A–C, F | Księgowość, Kontroling | Protokół testu: różnice < 1% wobec obliczenia ręcznego |
| **4. Start produkcyjny** | miesiąc wejścia taryfy | Pierwsze przeksięgowanie na koniec miesiąca wejścia. Przy starcie w trakcie miesiąca klucz stosowany proporcjonalnie do dni obowiązywania nowych cen | A–C | Księgowość | Pierwsze zamknięcie miesiąca w nowym układzie |
| **5. Raport miesięczny** | od 1. zamknięcia po starcie | Wskaźniki F1–F7 w układzie lat taryfowych | F | Kontroling | Raport stały |
| **6. Przychody i bilingi** | II – VI 2027 | Konta przychodów według taryfy, atrybut grupy W/S i rodzaju faktury, rozbicie abonamentu na odczyt i rozliczenie | E1–E3 | Dział Rozliczeń, IT (bilingi) | Pełna analityka przychodów najpóźniej od VII 2027 |
| **7. Ewidencja czasu pracy** | I – III 2027 (start), dalej stale | Karty pracy lub zlecenia: inkasenci, rozliczenia, BOK | D1–D4 | Kadry, kierownicy działu sprzedaży | Pełny rok danych przed kolejnym wnioskiem |
| **8. Przegląd półroczny** | IX 2027 | Lista kontrolna z kroku 5 | wszystkie | Kontroling, Główny Księgowy | Notatka z przeglądu, ewentualne korekty |
| **9. Zamknięcie roku obrotowego** | XII 2027 – III 2028 | Ujawnienie zmiany zasad w informacji dodatkowej; porównywalność 2026/2027 | A, C | Główny Księgowy | Sprawozdanie 2027 |
| **10. Rok 2 i 3 taryfy** | 01.03.2028, 01.03.2029 | Wymiana kluczy na wartości z `III Abon 2` i `III Abon 3` (arkusz `Klucze` z kroku 2); roczna kontrola luki rzeczywistej (F4) | B8, F8 | Kontroling, Księgowość | Klucze zaktualizowane z dniem zmiany cen |
| **11. Przygotowanie kolejnego wniosku** | od VIII 2029 | Zasilanie `AK 1-12`, `II SW/SK` w. 145–151 i `III Abon` z kont 72144/72244 i analityki przychodów | G1–G4 | Taryfy / Kontroling | Dane historyczne gotowe bez ręcznych korekt |

## Okres równoległy: zasady

- Od 15.02.2027 do startu księgi prowadzone są **w starym układzie**. Nowe przeksięgowanie liczone jest równolegle w raporcie, bez księgowania.
- Okres równoległy kończy się, gdy dwa kolejne zamknięcia miesiąca dają różnicę **< 1%** między automatem ERP a obliczeniem kontrolnym.
- **Brak korekt wstecz:** okresy sprzed wejścia taryfy nie są przeksięgowywane, bo stare ceny nie zawierały przeniesienia.

## Ścieżka krytyczna

Etap 0 (decyzje) → etap 1 (polityka rachunkowości) → etap 2 (ERP) → etap 3 (test) → etap 4 (start).
Opóźnienie decyzji z etapu 0 o więcej niż 4 tygodnie zagraża startowi razem z nowymi cenami. W takim wariancie awaryjnym przez pierwsze miesiące przeksięgowanie robione jest ręcznie (PK) na podstawie arkusza kluczy.

---

# Krok 5. Ryzyka i kontrola

## Rejestr ryzyk

| # | Ryzyko | Opis | Skala | Ograniczenie ryzyka |
|---|---|---|---|---|
| R1 | **Wolumen sprzedaży** | Koszty stałe działu sprzedaży (2,5 mln zł) przechodzą z abonamentu, który jest niezależny od zużycia, do ceny za m³. Spadek sprzedaży o 1% oznacza ok. **25 tys. zł** niepokrytych kosztów rocznie. Model zakłada wzrost wolumenów o 2–5% (`Założenia` w. 12–14, efekt wymiany wodomierzy) | średnia | Wskaźnik F4 miesięcznie; monitorowanie wolumenów wobec planu; uwzględnienie w kolejnym wniosku |
| R2 | **Subsydiowanie skrośne między odbiorcami** | Duzi odbiorcy (dużo m³) pokrywają koszt odczytu i rozliczenia małych odbiorców. Odbiorcy „tylko woda” i „tylko ścieki” płacą część kosztu tej drugiej usługi tylko przez cenę za m³, a nie przez abonament | średnia | Opisać w uzasadnieniu taryfy (zał. 2); w raporcie F7 pokazać koszt jednostkowy odczytu i rozliczenia |
| R3 | **Obszary poza Aglomeracją Opole** | Luka z odczytów w ATO i AP (ok. 49 tys. zł rocznie) obciąża ceny Aglomeracji Opole (krok 1, arkusz 3) | niska kwotowo, wysoka formalnie | Decyzja B10; ewentualna korekta modelu przed decyzją regulatora |
| R4 | **Ocena regulatora (PGW Wody Polskie)** | Przepisy taryfowe przewidują kalkulację opłaty abonamentowej z kosztów gotowości, odczytu i rozliczenia. Przeniesienie ich części do ceny za m³ wymaga uzasadnienia | średnia | Uzasadnienie w zał. 2; ewidencja czasu (D); spójność ksiąg z taryfą (A–C). **Podstawę prawną potwierdzić z radcą prawnym** |
| R5 | **Błędy w modelu przeniesione do ksiąg** | Przesunięte kolumny struktury w `Alok. koszt.` (K–M, w. 9–17), `#REF!` w `AK 1-12`, trzy różne proporcje woda/ścieki | średnia | Klucze brać tylko z `III Abon` (arkusz `Klucze`, krok 2); poprawić model przed kolejnym użyciem (zadanie 1) |
| R6 | **Wodomierze liczone dwa razy lub wcale** | Jeśli klucz 531-53 (B9) nie zostanie zmieniony, koszty wodomierzy zostaną w SW, a w dziale sprzedaży będzie ich mniej niż w taryfie (2025/26: 0,59 mln zamiast 1,71 mln zł). Księgi pokażą wtedy niższą lukę i wyższy koszt SW niż taryfa | wysoka | Zmiana klucza 531-53 przed startem; kontrola F6 |
| R7 | **Brak konta przeciwstawnego i wolnych numerów** | Nieznane konto przeciwstawne dla rozliczeń 503-4x-00000; możliwy konflikt numerów 72144/72244 | wysoka, blokuje start | Etap 0 harmonogramu |
| R8 | **Zmiana zasad rachunkowości** | Nowy sposób rozliczenia kosztu własnego zmienia porównywalność danych 2026/2027 | niska | Uchwała lub zarządzenie (etap 1); ujawnienie w informacji dodatkowej; uzgodnienie z biegłym |
| R9 | **Niezgodność okresów** | Rok taryfowy (III–II), rok obrotowy (I–XII) i okres danych wniosku (VIII–VII) różnią się, a klucze zmieniają się 1 marca | niska | Parametr klucza z datą obowiązywania; raport F w latach taryfowych |
| R10 | **BOK poza abonamentem** | Model nie ujmuje BOK (503-44, 130–236 tys. zł rocznie) w abonamencie, choć część jego pracy dotyczy odczytów i rozliczeń | niska | Ewidencja spraw BOK (D3); decyzja przy kolejnym wniosku |
| R11 | **Odchylenie kosztów od taryfy** | Stały klucz procentowy przenosi do m³ tę samą część kosztu niezależnie od jego poziomu. Wzrost kosztów działu sprzedaży zwiększa przeniesienie ponad kwotę z taryfy | średnia | Roczna kontrola F4 wobec F3 (próg 10%); korekta klucza od kolejnego roku taryfowego |

## Lista kontrolna po pierwszym półroczu (przegląd IX 2027)

| # | Co sprawdzić | Jak | Kryterium |
|---|---|---|---|
| K1 | Czy przeksięgowanie działa co miesiąc | Obroty 72144/72244 w każdym miesiącu od startu | brak miesięcy z zerowym obrotem |
| K2 | Czy klucze w ERP są zgodne z taryfą | Parametry ERP wobec arkusza `Klucze` (rok 1) | 100% zgodności |
| K3 | Czy kwota przeniesiona jest zgodna z planem | 72144 + 72244 (bez narzutu 551) wobec 6/12 z 2,51 mln zł | odchylenie ≤ 10% |
| K4 | Podział woda/ścieki | 72144 / (72144 + 72244) | ok. 48% (±2 p.p.) |
| K5 | Pokrycie kosztów abonamentem | Przychody z abonamentu / (503-41 + 503-42 + 503-43) | ok. 48% (±5 p.p.) |
| K6 | Wodomierze w odczytach | 503-41 materiały remontowe + 503-41-01-53153 | ok. 0,86 mln zł za półrocze |
| K7 | Narzut ogólny przeniesiony w całości | Saldo 551-71-72143/72243 po przeksięgowaniu na 72144/72244 | 0 zł na koszcie abonamentu |
| K8 | Wolumeny sprzedaży | Sprzedaż m³ wobec planu z `Założeń` w. 12–14 | odchylenie ≤ 2% |
| K9 | Analityka przychodów | Czy przychody mają taryfę, grupę W/S i składnik abonamentu | gotowe od VII 2027 |
| K10 | Ewidencja czasu pracy | Odsetek godzin działu sprzedaży z przypisaną czynnością | ≥ 95% |
| K11 | BOK i deszczówka bez zmian | 503-44 → 551-71-50344, 503-45 → 504-23 | brak przeksięgowań na 72144/72244 |
| K12 | Dokumentacja | Uchwała lub zarządzenie o zmianie planu kont, protokół testu, notatka decyzyjna | komplet |

Jeśli K3, K5 lub K8 przekroczą kryterium, sporządzić notatkę dla Zarządu z oceną wpływu na wynik roku taryfowego i propozycją korekty kluczy od 01.03.2028.

---

## Podsumowanie zadania 2 (kroki 1–5)

| Krok | Plik |
|---|---|
| 1. Ilościowe ujęcie przeniesienia | `Zad2_krok1_przeniesienie_abonamentu.xlsx` |
| 2. Mapa kont „było → ma być”, klucze, symulacja, wzór księgowań | `Zad2_krok2_mapa_kont.xlsx` |
| 3. Zalecenia A–G | `Zad2_krok3_zalecenia.md` |
| 4–5. Harmonogram, ryzyka, lista kontrolna | `Zad2_krok4-5_harmonogram_ryzyka.md` (ten plik) |
