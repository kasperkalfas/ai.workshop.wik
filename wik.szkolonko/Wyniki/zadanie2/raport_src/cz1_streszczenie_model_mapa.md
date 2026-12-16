# 1. Streszczenie

**Cel.** Raport odpowiada na zadanie 2: jakie zmiany trzeba wprowadzić w systemie księgowym, skoro nowa taryfa (2027–2030) przenosi część kosztów abonamentu do cen za 1 m³ wody i ścieków.

**Najważniejsze liczby (rok 1 taryfy).**

| Pozycja | Kwota |
|---|---|
| Koszty działu sprzedaży ujęte w kalkulacji abonamentu (odczyt i rozliczenie) | 4,83 mln zł |
| Przychody z abonamentu według stawek taryfy | 2,32 mln zł (48% kosztów) |
| **Koszty przeniesione do cen za 1 m³** | **2,51 mln zł** |
| w tym do ceny wody / ścieków | 1,20 / 1,31 mln zł |
| Lata 2 i 3 taryfy: kwota przeniesiona | 2,60 / 2,60 mln zł |
| Wodomierze i robocizna OiM przeniesione z sieci wodociągowej do odczytów | 1,71 mln zł |
| Saldo netto przepływu kosztów do cen za 1 m³ | ok. 0,8 mln zł |

**Główne wnioski.**

1. Model taryfowy nie zmniejsza kosztów działu sprzedaży. Bierze ich pełną wysokość, odejmuje przychód z abonamentu, a brakującą kwotę (lukę) dolicza do kosztów sieci wodociągowej (SW) i kanalizacyjnej (SK) Aglomeracji Opole.
2. Jeśli księgi zostaną bez zmian, abonament będzie co roku wykazywał stratę ok. 2,5 mln zł, a woda i ścieki odpowiednio zawyżoną marżę. Nie będzie też danych, które przy kolejnym wniosku pokażą, że przeniesienie zrealizowano zgodnie z taryfą.
3. Zalecamy zachować księgowanie źródłowe na kontach 503-41/42/43 i dodać miesięczne przeksięgowanie części kosztu na dwie nowe analityki kosztu własnego: „abonament przeniesiony do ceny wody” i „… do ceny ścieków” (propozycja 72144 i 72244). Przeksięgowanie robi się stałymi kluczami wziętymi z modelu.
4. Trzeba też zmienić klucz rozliczenia Działu Wodomierzy (531-53). W 2025/26 do odczytów trafiło 0,59 mln zł, a model zakłada 1,71 mln zł.
5. Do decyzji Zarządu: luka z odczytów w obszarach spoza Aglomeracji Opole jest w modelu doliczana do cen Aglomeracji Opole.

**Zakres raportu.**

- Rozdział 2: mechanizm przeniesienia w modelu i jego wielkość.
- Rozdział 3: mapa kont „było → ma być” i klucze.
- Rozdział 4: zalecenia A–G.
- Rozdział 5: harmonogram.
- Rozdział 6: ryzyka i lista kontrolna.
- Rozdział 7: pytania do Spółki i załączniki.

**Źródła.** Model `Taryfy 24.11.2026.xlsx` (wartości wyliczone w komórkach) oraz obroty kont z `Koszty.xlsx` za VIII 2023 – VII 2026. Sumy z rozdziałów 2–3 uzgodniono z modelem co do złotówki (`Założenia` w. 18, `II SW-AO` w. 145–146, `II SK-AO` w. 150–151).

# 2. Mechanizm przeniesienia w modelu taryfowym

## 2.1. Jak model liczy kwotę przeniesioną

1. **Koszty działu sprzedaży zostają w pełnej wysokości.** Model ich nie pomniejsza (arkusze `II SP O-AO`, `II SP O-ATO`, `II SP O-AP`, `II SP R`).
2. **Pule kosztów abonamentu** (`III Abon 1–3`, kol. HG):
   - odczyt = `II SP O-AO` + `O-ATO` + `O-AP`;
   - rozliczenie = `II SP R`, dzielone na: korespondencję (usługi pocztowe + 10% pozostałych kosztów), e-BOK (stała kwota) i pozostałe koszty.
3. **Przychody z abonamentu** (kol. HF) = stawka każdego składnika × planowana liczba odczytów lub rozliczeń. Stawki są celowo niższe od kosztów. Przykład z `Założeń`: stawka za odczyt to 6,12 zł, a koszt to ok. 25 zł.
4. **Luka** (kol. HH) = koszty puli − przychody z abonamentu.
5. **Podział luki na wodę i ścieki** (kol. HI i HJ) odbywa się proporcjonalnie do przychodów z abonamentu za wodę i za ścieki.
6. **Całą lukę model dolicza tylko do Aglomeracji Opole:** do `II SW-AO` w. 145–146 i `II SK-AO` w. 150–151 („Alokacja kosztów Dz. Sprzedaży – odczyt / rozliczenie”). Arkusze `II SK-ATO` i `II SK-AP` mają w tych wierszach 0.

## 2.2. Wielkość przeniesienia

| Rok taryfy | Pula | Koszty SP | Przychody z abonamentu | Przeniesione do m³ | w tym woda | w tym ścieki |
|---|---|---|---|---|---|---|
| Rok 1 | Odczyt | 3 231 842 | 1 173 298 | 2 058 544 | 1 011 662 | 1 046 882 |
| Rok 1 | Rozliczenie | 1 594 835 | 1 143 248 | 451 586 | 188 288 | 263 298 |
| **Rok 1** | **Razem** | **4 827 193** | **2 317 063** | **2 510 130** | **1 199 950** | **1 310 180** |
| Rok 2 | Razem | 4 892 011 | 2 291 449 | 2 600 562 | 1 242 729 | 1 357 833 |
| Rok 3 | Razem | 4 907 514 | 2 310 270 | 2 597 244 | 1 242 108 | 1 355 137 |

Kwoty w zł. Pula gotowości świadczenia usług (ok. 500 zł) jest w całości pokryta abonamentem.

## 2.3. Struktura kwoty przeniesionej (rok 1)

| Pula | Grupa kosztów | Koszt w puli | Przeniesione do m³ |
|---|---|---|---|
| Odczyt | Materiały (wodomierze) | 1 719 874 | 1 095 485 |
| Odczyt | Wynagrodzenia z narzutami | 833 700 | 531 031 |
| Odczyt | Koszty wydziałowe i działów pomocniczych | 380 674 | 242 473 |
| Odczyt | Usługi obce | 247 170 | 157 437 |
| Odczyt | Amortyzacja i pozostałe | 50 423 | 32 118 |
| Rozliczenie | Wynagrodzenia z narzutami | 1 281 826 | 425 384 |
| Rozliczenie | Usługi obce (głównie pocztowe) | 289 547 | 18 416 |
| Rozliczenie | Amortyzacja, materiały, pozostałe | 23 461 | 7 786 |

W ramach jednej puli udział przeniesiony jest dla każdej pozycji taki sam: odczyt 63,7%, rozliczenie średnio 28,3%. Dlatego w księgach można go zastosować jako stały klucz.

## 2.4. Model a księgi

| Pula w modelu | Konta w księgach | Zgodność (2025/26) |
|---|---|---|
| Odczyt (`II SP O-AO/ATO/AP`) | 503-41 | różnica 5 tys. zł (koszty ATO/AP ujęte w modelu poza 503-41) |
| Rozliczenie (`II SP R`) | 503-42 + 503-43 | pełna zgodność kosztów bezpośrednich |
| Narzut ogólny na abonament | 551-71-72143 + 72243 | model 317 tys. zł, księgi 350 tys. zł; w latach taryfowych model przyjmuje 0 |
| — | 503-44 BOK | poza kalkulacją abonamentu (w księgach koszt ogólny 551-71-50344) |
| — | 503-45 rozliczenie deszczówki | poza abonamentem (504-23) |

**Uwaga o wodomierzach.** Model przenosi wodomierze i robociznę OiM z sieci wodociągowej do odczytów (`Założenia` w. 17: 1,71 mln zł). Następnie ok. 64% kosztów odczytu wraca przez lukę do ceny za m³. Oba przeniesienia częściowo się znoszą: netto do cen za 1 m³ trafia ok. 0,80 / 0,82 / 0,75 mln zł w latach 1–3.

# 3. Mapa kont „było → ma być”

## 3.1. Zasada

Księgowanie źródłowe na kontach 503-41/42/43 zostaje bez zmian. Zmienia się tylko rozliczenie na koniec miesiąca. Koszt działu sprzedaży jest dzielony na:

- część pokrytą abonamentem: zostaje na koszcie własnym abonamentu woda / kanalizacja (72143 / 72243);
- część przeniesioną do ceny za 1 m³: trafia na nowe analityki 72144 (woda) i 72244 (ścieki). W zestawieniach dla taryfy sumują się z kosztem własnym SW (72111) i SK (72221).

## 3.2. Klucze z modelu

| Klucz | Stosować do | Rok 1 | Rok 2 | Rok 3 |
|---|---|---|---|---|
| Odczyt: część przeniesiona do m³ | 503-41 | 63,7% | 63,7% | 63,2% |
| Odczyt: w tym woda | część przeniesiona z 503-41 | 49,1% | 49,2% | 49,1% |
| Usługi pocztowe: część przeniesiona | 503-42-…-42901 | 6,3% | 11,6% | 9,4% |
| Pozostałe koszty rozliczeń: część przeniesiona | 503-42 (bez 42901), 503-43 | 33,2% | 33,8% | 32,8% |
| Rozliczenie: w tym woda | część przeniesiona z 503-42/43 | 41,7% | 41,8% | 41,9% |
| Narzut ogólny na abonament | 551-71-72143 → woda, 72243 → ścieki | 100% | 100% | 100% |

Źródło: `III Abon 1–3`, kol. HG–HJ. Klucze zmienia się z dniem zmiany cen (1 marca każdego roku taryfowego).

## 3.3. Mapa kont

| Element | Konto źródłowe | Rozliczenie dziś | Rozliczenie docelowe | Rodzaj zmiany | 2025/26 [zł] |
|---|---|---|---|---|---|
| Odczyty – Opole | 503-41-01 | 503-41-01-00000 → koszt własny abonamentu* | 36,3% zostaje na 72143/72243; 63,7% → 72144/72244 | nowe analityki i klucz | 2 014 035 |
| Odczyty – rozliczenie Działu Wodomierzy | 503-41-01-53153 | jak wyżej | jak wyżej | klucz jak odczyt | 586 452 |
| Odczyty – inne gminy (ISPA) | 503-41-21/31/41/51 | jak wyżej | jak wyżej, do decyzji Zarządu | nowe analityki i decyzja | 108 532 |
| Dział Wodomierzy – podział SW / SP | 531-53 | do SW (501-11) i SP (503-41) | do SP wodomierze i robocizna OiM według `Założeń` w. 17 | zmiana klucza | SW: 1 505 704 |
| Rozliczenia – usługi pocztowe | 503-42-01-42901 | koszt własny abonamentu* | 6,3% → 72144/72244 | nowe analityki i klucz | 401 838 |
| Rozliczenia – pozostałe rodzaje kosztów | 503-42-01 | koszt własny abonamentu* | 33,2% → 72144/72244 | nowe analityki i klucz | 1 079 324 |
| Sprzedaż – pozostałe | 503-43-01 | koszt własny abonamentu* | 33,2% → 72144/72244 | nowe analityki i klucz | 164 438 |
| Narzut ogólny – abonament woda | 551-71-72143 | koszt własny abonamentu woda | 100% → 72144 | przeksięgowanie | 189 097 |
| Narzut ogólny – abonament kanalizacja | 551-71-72243 | koszt własny abonamentu kanalizacja | 100% → 72244 | przeksięgowanie | 160 803 |
| Biuro Obsługi Klienta | 503-44-01 | 551-71-50344 | bez zmian | bez zmian | 132 836 |
| Rozliczenie kanalizacji deszczowej | 503-45-01 | 504-23-01-50345 | bez zmian | bez zmian | 21 933 |

\* Konto przeciwstawne dla rozliczeń 503-4x-00000 nie występuje w zestawieniu kont. Do potwierdzenia ze Spółką.

## 3.4. Symulacja na danych VIII 2025 – VII 2026

Klucze roku 1 zastosowano do kosztów z ksiąg za ostatni rok bazowy, tak jakby nowa taryfa już obowiązywała.

| Element | Koszt | Zostaje w abonamencie | → woda (72144) | → ścieki (72244) |
|---|---|---|---|---|
| Odczyty (503-41, łącznie z Działem Wodomierzy i innymi gminami) | 2 709 019 | 983 492 | 848 003 | 877 525 |
| Rozliczenia i pozostałe (503-42, 503-43) | 1 645 600 | 1 207 485 | 182 671 | 255 444 |
| Narzut ogólny (551-71-72143, 72243) | 349 900 | 0 | 189 097 | 160 803 |
| **Razem** | **4 704 518** | **2 190 976** | **1 219 770** | **1 293 771** |

Do ceny za 1 m³ przeszłoby **2,51 mln zł**, czyli prawie tyle, ile zakłada model. Zgodność jest jednak częściowo przypadkowa: w symulacji jest 0,35 mln zł narzutu ogólnego, którego model nie liczy, a koszty odczytu w księgach są niższe niż w modelu, bo nie zawierają jeszcze pełnego przeniesienia wodomierzy.

## 3.5. Wzór księgowań

| Krok | Kiedy | Wn | Ma | Kwota |
|---|---|---|---|---|
| 1 | bieżąco | 503-41/42/43 (rodzaje) | rozrachunki, magazyn, płace | koszt źródłowy, bez zmian |
| 2 | koniec miesiąca | koszt własny abonamentu 72143 / 72243* | 503-4x-OO-00000 | suma kosztów 503-41/42/43, bez zmian |
| 3 | koniec miesiąca (nowe) | 72144 / 72244 | 72143 / 72243 | koszt odczytu × klucz odczytu + koszt rozliczenia × klucz rozliczenia |
| 4 | koniec miesiąca (nowe) | 72144 / 72244 | 551-71-72143 / 72243 | 100% narzutu ogólnego |
| 5 | koniec roku (kontrola) | — | — | luka rzeczywista = koszt abonamentu przed krokiem 3 − przychody z abonamentu; porównać z krokiem 3, nie księgować |
