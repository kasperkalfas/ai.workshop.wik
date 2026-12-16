# Zadanie 2, krok 3: zalecenia do wdrożenia w systemie księgowym

**Temat:** przeniesienie części kosztów abonamentu do cen za 1 m³ wody i ścieków (taryfa 2027–2029)
**Podstawa:** model `Taryfy 24.11.2026.xlsx`, księgi `Koszty.xlsx` (VIII 2023 – VII 2026), wyniki kroków 1 i 2:
`Zad2_krok1_przeniesienie_abonamentu.xlsx`, `Zad2_krok2_mapa_kont.xlsx`.

---

## Punkt wyjścia w trzech zdaniach

1. W taryfie przychody z abonamentu pokrywają tylko ok. **48%** kosztów działu sprzedaży (odczyt i rozliczenie). Pozostałe **2,51 / 2,60 / 2,60 mln zł** (lata 1–3) wchodzi do cen za 1 m³: woda ok. 48%, ścieki ok. 52%.
2. Model nie zmniejsza kosztów działu sprzedaży, tylko „finansuje” ich część ceną za m³ (arkusze `III Abon 1–3`, kol. HH–HJ → `II SW-AO` w. 145–146, `II SK-AO` w. 150–151).
3. Jeśli księgi zostaną bez zmian, abonament będzie co roku wykazywał stratę ok. 2,5 mln zł, a woda i ścieki odpowiednio zawyżoną marżę. Przy kolejnym wniosku nie będzie się dało wykazać, że przeniesienie zostało zrealizowane zgodnie z taryfą.

---

## Zalecenie A. Plan kont

**Stan obecny.** Koszty działu sprzedaży są księgowane na 503-41 (odczyty), 503-42 (rozliczenia), 503-43 (pozostałe), 503-44 (BOK) i 503-45 (rozliczenie deszczówki), z segmentem rodzajowym i obszarem. Rozliczenie kosztu własnego idzie przez konta `503-4x-OO-00000`. Koszty ogólnozakładowe są rozliczane na abonament przez 551-71-72143 (woda) i 551-71-72243 (kanalizacja).

**Zalecenia.**

| # | Działanie | Rodzaj |
|---|---|---|
| A1 | **Nie zmieniać kont źródłowych 503-41/42/43.** Pełny koszt odczytu i rozliczenia jest potrzebny do kalkulacji abonamentu w kolejnym wniosku (`III Abon`) i do kontroli. | bez zmian |
| A2 | **Utworzyć dwie analityki kosztu własnego:** „abonament przeniesiony do ceny wody” i „abonament przeniesiony do ceny ścieków” (propozycja: **72144** i **72244**, w tym samym miejscu planu kont co 72143/72243). | nowe |
| A3 | Na 72143 / 72243 zostawić **tylko część kosztów pokrytą abonamentem**. | zmiana treści konta |
| A4 | **Zostawić 551-71-72143 i 72243** (narzut ogólny na abonament), ale przeksięgowywać je w 100% na 72144 / 72244. Model w latach taryfowych nie obciąża abonamentu narzutem (`II SP R` w. 141 = 0), a w księgach 2025/26 to 350 tys. zł (189 tys. woda + 161 tys. kanalizacja). | zmiana rozliczenia |
| A5 | W zestawieniach kosztu własnego sumować: **woda = 72111 + 72144**, **ścieki = 72221 + 72244**. | raportowanie |
| A6 | **Nie przenosić** BOK (503-44 → 551-71-50344) ani deszczówki (503-45 → 504-23-01-50345). Oba rozliczenia są zgodne z modelem. | bez zmian |

**Do potwierdzenia:** konto przeciwstawne dla rozliczeń `503-41/42/43-…-00000` (nie ma go w zestawieniu Koszty.xlsx) i wolne numery dla A2.

---

## Zalecenie B. Klucze podziału

**Stan obecny.** Brak klucza: koszt działu sprzedaży trafia w całości na koszt własny abonamentu.

**Stan w modelu.** Model używa trzech różnych proporcji woda/ścieki:
- odczyt: proporcja przychodów z abonamentu, ok. **49/51**;
- rozliczenie: ta sama metoda, ok. **42/58**;
- wodomierze (`Założenia` w. 17): stała **48/52**.

**Zalecenia.**

| # | Klucz | Rok 1 | Rok 2 | Rok 3 | Stosować do |
|---|---|---|---|---|---|
| B1 | Odczyt: część przeniesiona do m³ | 63,7% | 63,7% | 63,2% | wszystkie konta 503-41 |
| B2 | Odczyt: w tym woda | 49,1% | 49,2% | 49,1% | część z B1 |
| B3 | Usługi pocztowe: część przeniesiona | 6,3% | 11,6% | 9,4% | 503-42-…-42901 |
| B4 | Pozostałe koszty rozliczeń: część przeniesiona | 33,2% | 33,8% | 32,8% | 503-42 (bez 42901), 503-43 |
| B5 | Rozliczenie: w tym woda | 41,7% | 41,8% | 41,9% | część z B3 i B4 |
| B6 | Narzut ogólny na abonament | 100% | 100% | 100% | 551-71-72143 → woda, 72243 → ścieki |

- **B7. Stosować klucze z modelu, a nie jedną proporcję 48/52.** Tylko wtedy koszt przeniesiony w księgach odpowiada kwocie, która jest w zatwierdzonej cenie.
- **B8. Klucze wpisać do systemu jako parametr na rok taryfowy,** zmieniany z dniem wejścia nowych cen. Każda zmiana wymaga udokumentowanego źródła (arkusz i komórka modelu).
- **B9. Klucz Działu Wodomierzy (531-53).** Model zakłada przeniesienie wodomierzy i robocizny OiM z sieci (SW) do odczytów (SP): **1,71 / 1,78 / 1,85 mln zł**. W 2025/26 księgi rozliczyły Dział Wodomierzy tak:
  - do sieci (501-11-01-0-53153): 1,51 mln zł;
  - do odczytów (503-41-01-53153): 0,59 mln zł.

  Zalecenie: zmienić klucz 531-53 tak, żeby wymiana i legalizacja wodomierzy oraz robocizna OiM trafiały na 503-41. Ok. 64% z tego wraca przez klucz B1 do ceny za m³, więc **netto ceny za m³ rosną o ok. 0,8 mln zł rocznie, a nie o 2,5 mln**.
- **B10. Obszary poza Aglomeracją Opole.** Odczyty w Izbicku, Komprachcicach, Prószkowie i Tarnowie Op. (503-41-21/31/41/51, ok. 109 tys. zł w 2025/26) model przenosi do cen Aglomeracji Opole. Zalecenie: do czasu decyzji stosować B1 również do tych kont, ale zaksięgować je z segmentem obszaru, żeby w razie korekty można je było wyodrębnić.

---

## Zalecenie C. Rozliczenie kosztów ogólnozakładowych (551-71)

**Stan obecny.** W 2025/26 konta 551-71-72143 i 72243 otrzymały 350 tys. zł, ok. 1,3% kosztów ogólnych.

**Stan w modelu.** `Alok. koszt.` w. 32: „503 – Koszt własny abonament: alokowane proporcjonalnie na wodę i ścieki”. W latach taryfowych abonament nie dostaje narzutu ogólnego.

**Zalecenia.**
- **C1.** Utrzymać dotychczasowy klucz 551-71 (łącznie z 72143/72243), a narzut na abonament przeksięgowywać w 100% na 72144/72244 (A4). Dzięki temu pełny koszt abonamentu „z narzutem” jest nadal widoczny przy kolejnym wniosku.
- **C2. Alternatywa (prostsza, z utratą informacji):** od pierwszego roku taryfowego ustawić klucz 0% dla 72143/72243 i podzielić ich udział między 72111 i 72221.
- **C3.** Uwaga do zadania 1: w `Alok. koszt.` kolumny „Struktura % rok taryfowy” (K–M, w. 9–17) są przesunięte względem kont w kol. C. Na przykład przy 72143 widać 26,3%, czyli udział SK. Przed użyciem tych kolumn jako klucza w księgach trzeba je poprawić.

---

## Zalecenie D. Ewidencja czasu pracy i zleceń

**Uzasadnienie.** Wynagrodzenia z narzutami to główny składnik przenoszonych kosztów. W roku 1: odczyt 0,53 mln zł z 2,06 mln zł przeniesienia, rozliczenie 0,43 mln zł z 0,45 mln zł. Regulator (PGW Wody Polskie) może zakwestionować przeniesienie, jeśli podział kosztów osobowych nie ma podstawy w danych źródłowych.

**Zalecenia.**
- **D1. Inkasenci (503-41):** ewidencja czasu (karta pracy lub zlecenie w systemie) w podziale: odczyt wodomierzy, wymiana i montaż wodomierzy, kontrole i plombowanie, prace dla deszczówki, prace odpłatne (511).
- **D2. Dział rozliczeń (503-42/43):** podział czasu: wystawianie faktur, korespondencja, windykacja, rozliczenia deszczówki (503-45), obsługa reklamacji.
- **D3. BOK (503-44):** jeśli BOK ma w przyszłości wejść do abonamentu, wprowadzić ewidencję spraw abonamentowych (zmiana danych, odczyty zgłaszane, e-BOK). Na razie BOK zostaje w kosztach ogólnych.
- **D4.** Dane z D1–D3 służą do corocznej weryfikacji kluczy B1–B5 oraz do kalkulacji `III Abon` przy kolejnym wniosku, w tym stawki za odczyt. Według `Założeń` dziś to 6,12 zł, a powinno być ok. 25 zł.

---

## Zalecenie E. Przychody

**Stan w modelu.** Abonament jest kalkulowany osobno dla grup W1…W12(e) i S1…S18(e) w każdej taryfie (Aglomeracja Opole, Turawa, Tarnów Op., Prószków, hurt). Stawka składa się z odczytu, wystawienia faktury i wysyłki (papier / e-faktura).

**Zalecenia.**
- **E1. Rozdzielić konta przychodów** co najmniej na: woda m³, ścieki m³, abonament woda, abonament ścieki, wody opadowe. Każde z segmentem taryfy: Opole, Turawa, Prószków, Tarnów Op., hurt.
- **E2. W systemie bilingowym** dodać do pozycji faktury atrybut grupy taryfowej (W1…, S1…) i rodzaju faktury (papierowa / e-faktura). To pozwoli bez ręcznego parsowania PDF przygotować zestawienie sprzedaży z zadania 4/5 i oszacować liczbę odbiorców.
- **E3. Rozbić przychód z abonamentu na składniki** (odczyt / rozliczenie) według stawek z taryfy. Wtedy można liczyć lukę rzeczywistą osobno dla puli odczytu i rozliczenia (zalecenie F2).
- **E4.** Przychody ze sprzedaży wody i ścieków za m³ **nie wymagają osobnej analityki na „część abonamentową”**. Wystarczy, że koszt przeniesiony jest identyfikowalny (72144/72244).

---

## Zalecenie F. Raportowanie zarządcze (miesięcznie)

| # | Wskaźnik | Wzór | Wartość odniesienia (rok 1 taryfy) |
|---|---|---|---|
| F1 | Koszt działu sprzedaży w abonamencie | 503-41 + 503-42 + 503-43 | 4,83 mln zł / rok |
| F2 | Pokrycie kosztów abonamentem | przychody z abonamentu / F1 | 48% |
| F3 | Koszt przeniesiony do m³ (księgowo) | 72144 + 72244 | 2,51 mln zł (bez narzutu ogólnego) |
| F4 | Luka rzeczywista | F1 + narzut 551 − przychody z abonamentu | porównać z F3 |
| F5 | Przeniesienie: woda / ścieki | 72144 / 72244 | 1,20 / 1,31 mln zł |
| F6 | Wodomierze w odczytach | 503-41 (materiały remontowe + rozliczenie 531-53) | 1,71 mln zł |
| F7 | Koszt jednostkowy odczytu i rozliczenia | F1 według pul / liczba odczytów i faktur | stawki z `III Abon` |

- **F8.** Gdy różnica F4 − F3 przekracza np. 10% rocznie, to sygnał do korekty kluczy w kolejnym roku taryfowym. Różnicy nie księgować.
- **F9.** Raport w układzie lat taryfowych (VIII–VII), żeby dało się go zestawić z wnioskiem.

---

## Zalecenie G. Sprawozdawczość taryfowa (kolejny wniosek)

**Stan obecny.** `AK 1-12` ma już kolumny działu sprzedaży na poziomie konta: AK `503-41-01`, AL–AO `503-41-21/31/41/51`, AP `503-42-01`, AQ `503-43-01`, AR `503-44-01`. W 2025/26 wartości zgadzają się z księgami, np. AK = 2 600 487 zł, AP = 1 481 162 zł.

**Zalecenia.**
- **G1.** Zostawić układ kolumn AK–AR. Dodać w `AK 1-12` wiersz pamięciowy „w tym przeniesione do ceny wody / ścieków” zasilany z 72144 / 72244.
- **G2.** Wiersze `II SW-AO` w. 145–146 i `II SK-AO` w. 150–151 („Alokacja kosztów Dz. Sprzedaży – odczyt / rozliczenie”) zasilać w danych historycznych kolejnego wniosku z 72144 / 72244. Dziś w latach historycznych (kol. F–H) są zerami.
- **G3.** `III Abon` kol. HG (pule kosztów) zasilać bezpośrednio z kont 503-41 i 503-42/43. Kol. HF (przychody) zasilać z analityki przychodów z E3.
- **G4.** Naprawić błędy `#REF!` w nagłówkach `AK 1-12` (kol. BA–BC, w. 4–8).

---

## Podsumowanie zaleceń

| Priorytet | Zalecenie | Kto | Warunek startu |
|---|---|---|---|
| 1 | A2–A5: analityki 72144/72244, przeksięgowanie miesięczne | Księgowość + IT/ERP | potwierdzenie konta przeciwstawnego i numerów |
| 1 | B1–B8: klucze z modelu jako parametr roczny | Księgowość / Kontroling | zatwierdzenie taryfy |
| 1 | B9: zmiana klucza Działu Wodomierzy (531-53) | Księgowość + Dział Wodomierzy | decyzja o zakresie robocizny OiM |
| 2 | C1: przeksięgowanie narzutu 551-71 na abonament | Księgowość | wraz z A2 |
| 2 | E1–E3: analityka przychodów | Rozliczenia + IT (bilingi) | — |
| 2 | F1–F9: raport miesięczny | Kontroling | po A2 i E3 |
| 3 | D1–D4: ewidencja czasu pracy | Kadry + kierownicy SP | — |
| 3 | G1–G4: przygotowanie danych do kolejnego wniosku | Kontroling / taryfy | po pierwszym roku |
| decyzja | B10: odczyty spoza Aglomeracji Opole | Zarząd | — |

**Następne kroki planu:** krok 4, czyli harmonogram wdrożenia (daty w zgodzie z wejściem taryfy, okres równoległy), oraz krok 5, czyli ryzyka i lista kontrolna.
