# Blok E Dnia 1 — pokaz systemów AI: jedna awaria, dziewięć narzędzi

Scenariusz pokazu na żywo do bloku **E. Przedstawienie narzędzi GenAI** (12:15–13:15). Obejmuje
9 systemów AI ze slajdów 47–56 prezentacji `day-1-wik-A-B-wstep-do-ai.pptx`. Na każdy system
przypada jedno zadanie na około 10 minut.

Wszystkie zadania opowiadają **tę samą historię**: nocną awarię magistrali na ul. Fabrycznej
(dane fikcyjne). Każde narzędzie przejmuje jeden etap pracy po awarii. Dzięki temu widać, że
różnią się nie tym, „który model jest mądrzejszy", tylko tym, **skąd biorą wiedzę i co oddają
na końcu**.

Dla jeszcze wyraźniejszej różnicy każde zadanie kończy się tym samym **pytaniem kontrolnym**
(patrz niżej). Odpowiedzi narzędzi będą różne i właśnie to jest puenta pokazu.

> **Czas.** 9 zadań × 10 min = 90 min, a blok E ma 60 min. Wariant 60-minutowy jest na końcu
> tego pliku.

---

## Pytanie kontrolne (to samo w każdym zadaniu)

```
Ile awarii było w strefie Północ w marcu 2026 i jaki był średni czas naprawy?
```

**Klucz:** 3 awarie, średni czas naprawy **4,2 h** (z `materialy/awarie_2026.csv`; skrypt
`generuj_awarie.py` odtwarza plik i wypisuje klucz).

Odpowiedź da się policzyć tylko z naszego pliku. Narzędzie, które nie ma do niego dostępu,
powinno powiedzieć „nie wiem". Jeśli poda liczbę, to **halucynuje**, a to też warto pokazać sali.

---

## Różnice w jednej tabeli (slajd podsumowujący)

| # | System | Skąd bierze wiedzę | Co oddaje | Pytanie kontrolne | Do czego w WiK |
|---|---|---|---|---|---|
| 1 | ChatGPT | Z modelu i z tego, co wkleisz | Tekst w czacie | Nie wie (albo zmyśla) | Szkice pism i komunikatów |
| 2 | Gemini | Z modelu, zdjęć i wyszukiwarki Google | Tekst ze zdjęcia, opis obrazu | Nie wie, nie znajdzie w sieci | Zdjęcie z terenu → tekst |
| 3 | Perplexity | Z internetu, na bieżąco | Odpowiedź z przypisami | Nie znajdzie, bo tego nie ma w sieci | Przepisy, rynek, fakty ze źródłem |
| 4 | Gemini Notebook (NotebookLM) | **Tylko** z wgranych dokumentów | Odpowiedź z cytatem z dokumentu | „Nie ma tego w źródłach" | Procedury, instrukcje, regulaminy |
| 5 | MS Copilot | Z poczty, plików i spotkań w M365 (wg uprawnień) | Streszczenie, zadania, szkic odpowiedzi | Odpowie, jeśli plik jest w OneDrive | Poczta, Teams, Word, Excel |
| 6 | Databricks Genie | Z firmowej bazy danych | Liczby i tabela **plus zapytanie SQL** | **3 awarie, 4,2 h** + widać zapytanie | Pytania do danych bez działu IT |
| 7 | Claude Code | Z plików na dysku, na których pracuje | **Gotowe pliki** (Excel, notatka) | **3 awarie, 4,2 h** + liczy na pliku | Powtarzalna praca na plikach |
| 8 | GitHub Copilot | Z kodu, który piszesz | Program do uruchamiania co miesiąc | **3 awarie, 4,2 h** z programu | Automatyzacja w dziale IT |
| 9 | Gamma | Z tekstu, który podasz | Gotowa prezentacja | — (sprawdzamy, czy nie zmieniła liczb) | Slajdy na zarząd w 5 minut |

Najkrócej: **czat → internet → nasze dokumenty → nasza poczta → nasza baza → nasze pliki →
nasz kod → prezentacja.** Im dalej w tabeli, tym bliżej danych firmy i tym ważniejsze są
uprawnienia i bezpieczeństwo.

---

## Przygotowanie przed szkoleniem

- [ ] Konta prowadzącego zalogowane w osobnych kartach: ChatGPT, Gemini, Perplexity,
      NotebookLM, Gamma, Databricks (Genie), M365 z Copilotem.
- [ ] VS Code z GitHub Copilot i Claude Code w terminalu. Folder roboczy z kopią `materialy/`.
- [ ] `notatka_dyspozytora.txt` wydrukowana. Dopisz na niej ręcznie 2–3 uwagi
      (do zadania 2: zdjęcie telefonem).
- [ ] Maile z `materialy/maile_awaria.txt` wysłane jako jeden wątek na testową skrzynkę M365
      (zadanie 5). `awarie_2026.csv` wgrany do OneDrive tego konta.
- [ ] `awarie_2026.csv` wgrany do Databricks jako tabela `awarie_2026`. Przestrzeń Genie
      utworzona na tej tabeli (zadanie 6).
- [ ] Do każdego zadania zrzut ekranu z próby generalnej jako plan B (brak internetu, limit
      konta, brak licencji).
- [ ] Wszystko na **kontach prowadzącego i danych fikcyjnych**. Żadnych danych WiK,
      nazwisk ani prawdziwych skrzynek.

## Materiały (folder `materialy/`)

| Plik | Do zadania | Co zawiera |
|---|---|---|
| `notatka_dyspozytora.txt` | 1, 2, 4 | Chaotyczny zapis nocnej awarii AW-2026-026 |
| `procedura_przerwa_w_dostawie.md` | 4 | Fikcyjna procedura P-07 informowania odbiorców |
| `maile_awaria.txt` | 5 | Trzy maile w jednym wątku: kierownik zmiany, rzecznik, dyrektor |
| `awarie_2026.csv` | 5, 6, 7, 8 | Rejestr 106 awarii styczeń–listopad 2026 (separator `;`) |
| `generuj_awarie.py` | — | Odtwarza `awarie_2026.csv` i wypisuje klucz |

---

## Zadanie 1 — ChatGPT (slajd 51) · 10 min

**Czym się wyróżnia:** czat ogólnego przeznaczenia. Nie zna naszych danych, wie tylko to, co
mu wkleimy. Bardzo dobrze pisze, ale nie sprawdza faktów.

**Na wejściu:** wklejona `notatka_dyspozytora.txt` · **Na wyjściu:** trzy wersje komunikatu.

| Minuty | Co robisz |
|---|---|
| 0–1 | Pokazujesz notatkę dyspozytora: tak wygląda materiał „z życia". |
| 1–5 | Wklejasz notatkę i polecenie. Czytasz na głos wersję SMS i liczysz znaki. |
| 5–7 | Prosisz o wersję „spokojniejszą" i „bardziej konkretną". Ten sam model daje różne odpowiedzi. |
| 7–9 | Pytanie kontrolne. |
| 9–10 | Wniosek dla sali. |

**Polecenie:**

```
Jesteś rzecznikiem prasowym przedsiębiorstwa wodociągowego.
Poniżej jest notatka dyspozytora z nocnej awarii.
Napisz trzy komunikaty dla mieszkańców:
1) na stronę www (do 120 słów),
2) SMS (do 160 znaków),
3) dla lokalnego radia (do 30 sekund czytania).
Nie dopisuj faktów, których nie ma w notatce. Godziny przepisz dokładnie.

[wklej notatkę]
```

**Pytanie kontrolne → czego się spodziewać:** ChatGPT nie ma pliku z awariami. Dobra odpowiedź to
„nie mam tych danych". Jeśli poda liczbę, pokaż sali, że to **halucynacja**: brzmi pewnie,
a nie ma skąd tego wiedzieć.

**Co powiedzieć sali:** „Świetnie pisze, ale wie tylko to, co mu daliście. Za fakty odpowiada
człowiek". Sprawdź też, czy w komunikacie nie pojawiła się godzina albo ulica spoza notatki.

---

## Zadanie 2 — Gemini (slajd 48) · 10 min

**Czym się wyróżnia:** przyjmuje **obraz** prosto z telefonu (zdjęcie, skan, odręczne pismo)
i jest połączony z wyszukiwarką Google.

**Na wejściu:** zdjęcie wydrukowanej notatki z odręcznymi dopiskami · **Na wyjściu:** czysty
tekst i lista braków.

| Minuty | Co robisz |
|---|---|
| 0–2 | Robisz telefonem zdjęcie wydruku z odręcznymi dopiskami i wgrywasz je do Gemini. |
| 2–6 | Polecenie. Pokazujesz, że odczytał też pismo ręczne. |
| 6–8 | Pytanie kontrolne. |
| 8–10 | Różnica wobec zadania 1: tam tekst trzeba było wkleić, tu wystarczy zdjęcie. |

**Polecenie:**

```
Na zdjęciu jest notatka dyspozytora z awarii, z odręcznymi dopiskami.
1) Przepisz ją jako uporządkowaną oś czasu (godzina – zdarzenie).
2) Odręczne dopiski zaznacz osobno.
3) Wypisz, czego brakuje, żeby z tej notatki zrobić raport po awarii.
Jeśli czegoś nie da się odczytać, napisz [nieczytelne] – nie zgaduj.
```

**Pytanie kontrolne → czego się spodziewać:** Gemini może spróbować poszukać w Google, ale
niczego nie znajdzie, bo tych danych nie ma w internecie. Dobra odpowiedź to „nie mam dostępu".

**Co powiedzieć sali:** „Zdjęcie z terenu, protokół, tabliczka znamionowa pompy: AI czyta
obrazy. Pamiętajcie jednak, że zdjęcie też jest daną. Na zdjęciu nie może być twarzy
ani adresu odbiorcy".

---

## Zadanie 3 — Perplexity (slajdy 49–50) · 10 min

**Czym się wyróżnia:** szuka **w internecie na bieżąco** i przy każdym zdaniu podaje źródło,
które można kliknąć.

**Na wejściu:** samo pytanie · **Na wyjściu:** odpowiedź z przypisami.

| Minuty | Co robisz |
|---|---|
| 0–1 | „Rzecznik pyta: czy w ogóle musieliśmy informować radio?" |
| 1–5 | Polecenie. Pokazujesz przypisy [1], [2]… |
| 5–7 | **Klikasz jedno źródło** i sprawdzasz, czy naprawdę jest tam to, co napisał Perplexity. |
| 7–9 | Pytanie kontrolne. |
| 9–10 | Wniosek. |

**Polecenie:**

```
Jakie obowiązki informacyjne wobec odbiorców ma w Polsce przedsiębiorstwo wodociągowo-
kanalizacyjne przy planowanej i nieplanowanej przerwie w dostawie wody?
Podaj podstawę prawną (ustawa, artykuł) i terminy.
Korzystaj tylko z oficjalnych źródeł: ISAP, gov.pl, wody.gov.pl.
```

**Pytanie kontrolne → czego się spodziewać:** „Nie znalazłem takich danych". **To jest
poprawna odpowiedź.** Perplexity zna internet, a nie nasz rejestr awarii.

**Co powiedzieć sali:** „Przypis to nie dowód, tylko adres dowodu. Kliknijcie go". Pokaż
różnicę z zadaniem 1: ChatGPT „pamięta" przepisy z treningu, Perplexity je **wyszukuje**
i pokazuje, skąd są.

---

## Zadanie 4 — Gemini Notebook / NotebookLM (slajd 53) · 10 min

**Czym się wyróżnia:** odpowiada **wyłącznie na podstawie wgranych dokumentów** i przy każdej
odpowiedzi pokazuje cytat. To RAG z bloku B w praktyce.

**Na wejściu:** `procedura_przerwa_w_dostawie.md` i `notatka_dyspozytora.txt` · **Na
wyjściu:** lista zgodności z procedurą, z cytatami.

| Minuty | Co robisz |
|---|---|
| 0–2 | Nowy notatnik, wgrywasz dwa pliki. |
| 2–6 | Polecenie 1. Klikasz numer przypisu, a NotebookLM podświetla fragment procedury. |
| 6–7 | Polecenie 2, celowo spoza dokumentów. |
| 7–9 | Pytanie kontrolne. |
| 9–10 | Wniosek. Wspomnij, że NotebookLM umie zrobić podsumowanie audio, „podcast" z dokumentów. |

**Polecenie 1:**

```
Porównaj przebieg awarii z notatki dyspozytora z procedurą P-07.
Dla każdego punktu procedury napisz: spełniony / niespełniony / brak informacji, z cytatem.
```

**Klucz:** niespełnione: komunikat www (zasuwy 4:20, www 7:15, a limit to 60 min) i radio
(przerwa ok. 16 h, a obowiązek jest od 12 h). Spełnione: beczkowozy najpierw do szkoły
i przychodni. Brak informacji: powiadomienie rzecznika. Do zrobienia: kontrola jakości
w 3 punktach i komunikat końcowy.

**Polecenie 2 (pułapka):**

```
Ile kosztowała naprawa tej awarii?
```

Oczekiwana odpowiedź: **nie ma tego w źródłach.**

**Pytanie kontrolne → czego się spodziewać:** też „nie ma w źródłach". Tu to **zaleta**:
narzędzie nie zgaduje.

**Co powiedzieć sali:** „Wgrywacie instrukcje, regulaminy, taryfę, a pracownik pyta i dostaje
odpowiedź z cytatem. Różnica wobec ChatGPT: tu odpowiedź musi mieć pokrycie w Waszym
dokumencie".

---

## Zadanie 5 — MS Copilot (slajd 52) · 10 min

**Czym się wyróżnia:** pracuje **wewnątrz Microsoft 365**: na poczcie, plikach w OneDrive
i SharePoint oraz spotkaniach w Teams. Ma dostęp tylko do tego, do czego ma dostęp
zalogowany użytkownik. Niczego nie trzeba kopiować.

**Na wejściu:** wątek trzech maili w Outlooku i plik `awarie_2026.csv` w OneDrive · **Na
wyjściu:** streszczenie, lista zadań i szkic odpowiedzi.

| Minuty | Co robisz |
|---|---|
| 0–1 | Otwierasz wątek „Awaria Fabryczna 23.02 – wnioski". Nic nie wklejasz. |
| 1–5 | Polecenie 1 w Outlooku, potem szkic odpowiedzi dyrektora. |
| 5–7 | Excel z `awarie_2026.csv`: pytanie kontrolne do Copilota w Excelu. |
| 7–9 | Ta sama treść w Copilot Chat **bez** pliku i porównanie. |
| 9–10 | Wniosek. Zapowiedź: pełne porównanie Copilot i Claude jest w Dniu 2, blok D. |

**Polecenie 1 (Outlook):**

```
Streść ten wątek w 3 punktach. Wypisz zadania: co, kto, do kiedy.
Zaznacz, gdzie nie podano terminu.
```

**Pytanie kontrolne → czego się spodziewać:** w Excelu z plikiem odpowie poprawnie (3 awarie,
4,2 h). W czacie bez pliku nie ma danych. **To samo narzędzie** daje różne odpowiedzi
w zależności od tego, do czego ma dostęp.

**Co powiedzieć sali:** „Copilot widzi to, co Wy widzicie. Jeśli uprawnienia w firmie są zbyt
szerokie, Copilot to bezlitośnie pokaże. Porządek w uprawnieniach trzeba zrobić przed wdrożeniem".

---

## Zadanie 6 — Databricks Genie (slajd 55) · 10 min

**Czym się wyróżnia:** pytanie zadajesz po polsku, a odpowiedź dostajesz z **firmowej bazy
danych**. Genie pokazuje też **zapytanie SQL**, którym ją policzył, więc wynik można
sprawdzić.

**Na wejściu:** tabela `awarie_2026` w Databricks · **Na wyjściu:** liczby, tabela, wykres
i zapytanie SQL.

| Minuty | Co robisz |
|---|---|
| 0–1 | „Dyrektor pyta w mailu: ile było awarii magistral i czy to ten sam materiał?" |
| 1–5 | Polecenie. Rozwijasz „Pokaż kod" i czytasz zapytanie po ludzku. |
| 5–7 | Pytanie kontrolne. |
| 7–9 | Pytanie dodatkowe: „Pokaż to na wykresie wg miesięcy". |
| 9–10 | Wniosek. |

**Polecenie:**

```
Ile było awarii typu "rura magistralna" w 2026 roku? Podaj datę, strefę, materiał
i liczbę odbiorców bez wody dla każdej z nich.
```

**Klucz:** 4 awarie magistral. Materiały: żeliwo szare 2, PE 1, stal 1, czyli **nie** ten sam
materiał. W całym rejestrze dominuje żeliwo szare: 44 ze 106 awarii.

**Pytanie kontrolne → czego się spodziewać:** **3 awarie, 4,2 h**, a pod spodem widoczny
`WHERE strefa = 'Północ' AND …`.

**Co powiedzieć sali:** „Różnica wobec czatu: liczba nie jest »napisana«, tylko **policzona**
na Waszych danych, a sposób liczenia widać. Tak wygląda AI, któremu może zaufać zarząd".

**Plan B:** zrzuty ekranu z próby generalnej (Genie wymaga przestrzeni roboczej Databricks).

---

## Zadanie 7 — Claude Code (slajd 47) · 10 min

**Czym się wyróżnia:** to **agent**, a nie czat. Dostaje cel, sam planuje kroki, prosi
o zgodę na zmiany i **tworzy pliki** na dysku.

**Na wejściu:** folder z `awarie_2026.csv` i `notatka_dyspozytora.txt` · **Na wyjściu:**
plik Excel z zestawieniem i wykresem oraz notatka na zarząd.

| Minuty | Co robisz |
|---|---|
| 0–1 | Terminal w folderze roboczym, `claude`. |
| 1–6 | Polecenie. Pokazujesz plan, prośbę o zgodę i powstające pliki. |
| 6–8 | Otwierasz utworzony Excel i notatkę. |
| 8–9 | Pytanie kontrolne. |
| 9–10 | Wniosek. |

**Polecenie:**

```
W tym folderze jest rejestr awarii awarie_2026.csv (separator ;) i notatka dyspozytora.
Przygotuj na posiedzenie zarządu:
1) plik zestawienie_awarii_2026.xlsx: liczba awarii wg strefy i wg materiału
   oraz wykres liczby awarii w kolejnych miesiącach,
2) plik notatka_zarzad.md: maks. 1 strona, 3 wnioski z liczbami,
   osobny akapit o awarii AW-2026-026.
Nie zmieniaj plików źródłowych. Najpierw pokaż plan.
```

**Pytanie kontrolne → czego się spodziewać:** **3 awarie, 4,2 h**. Claude Code liczy to na
pliku i może pokazać, jak to zrobił.

**Co powiedzieć sali:** „ChatGPT napisałby Wam, jak to zrobić. Claude Code **to robi**:
otwiera pliki, liczy, zapisuje. W przyszłym miesiącu wystarczy to samo polecenie na nowym
pliku".

---

## Zadanie 8 — GitHub Copilot (slajd 56) · 10 min

**Czym się wyróżnia:** asystent **programisty** w edytorze kodu. Podpowiada kolejne linie
w trakcie pisania. Wynikiem jest program, który można uruchamiać co miesiąc bez AI.

**Na wejściu:** pusty plik `raport.py` w VS Code · **Na wyjściu:** działający skrypt.

| Minuty | Co robisz |
|---|---|
| 0–1 | „To narzędzie dla Waszego działu IT, nie dla zarządu. Ale warto wiedzieć, co potrafi." |
| 1–5 | Wpisujesz komentarz, a Copilot podpowiada kod (szary tekst). Akceptujesz klawiszem Tab. |
| 5–7 | Uruchamiasz skrypt: wynik w terminalu. |
| 7–9 | Pytanie kontrolne: skrypt liczy je dla dowolnej strefy i miesiąca. |
| 9–10 | Wniosek. |

**Komentarz na początku pliku:**

```python
# Wczytaj awarie_2026.csv (separator ;, kodowanie utf-8-sig).
# Policz liczbę awarii i średni czas_naprawy_h dla podanej strefy i miesiąca.
# Wypisz wynik po polsku, z przecinkiem dziesiętnym.
# Przykład: strefa "Północ", miesiąc 3.
```

**Pytanie kontrolne → czego się spodziewać:** **3 awarie, 4,2 h**, ale tym razem z programu,
a nie z rozmowy.

**Co powiedzieć sali:** „Różnica wobec Claude Code: tu programista pisze, a AI podpowiada.
W Claude Code wydajecie polecenie, a AI wykonuje całą pracę. Jedno i drugie kończy się
automatyzacją".

---

## Zadanie 9 — Gamma (slajd 54) · 10 min

**Czym się wyróżnia:** z tekstu robi **gotową, zaprojektowaną prezentację**: układ, grafiki,
kolory.

**Na wejściu:** `notatka_zarzad.md` z zadania 7 · **Na wyjściu:** 4 slajdy na zarząd.

| Minuty | Co robisz |
|---|---|
| 0–1 | „Dyrektor pytał: kto zrobi 3–4 slajdy na zarząd 3.03?" |
| 1–5 | Wklejasz notatkę i polecenie, Gamma generuje slajdy. |
| 5–8 | **Kontrola liczb:** porównujesz każdą liczbę na slajdach z notatką (2917 odbiorców, 16,4 h, 4 magistrale). |
| 8–10 | Wniosek i zamknięcie całego pokazu tabelą różnic. |

**Polecenie:**

```
Zrób 4 slajdy dla zarządu przedsiębiorstwa wodociągowego z poniższej notatki.
Tytuł każdego slajdu ma być wnioskiem z liczbą, np. "Awaria na Fabrycznej: 2 917 odbiorców bez wody przez 16 h".
Nie dodawaj żadnych liczb, których nie ma w notatce. Styl: spokojny, bez zdjęć stockowych.

[wklej notatkę]
```

**Zamiast pytania kontrolnego:** sprawdź, czy Gamma **nie dopisała** liczb ani ikon
z wymyślonymi statystykami. To częsty błąd narzędzi do prezentacji.

**Co powiedzieć sali:** „Od notatki dyspozytora o 3:40 do slajdów na zarząd. Każdy etap zrobiło
inne narzędzie. Na każdym etapie człowiek sprawdzał fakty i liczby".

---

## Wariant 60 minut

Blok E ma 60 min, a pełny pokaz zajmuje 90 min. Proponowany podział:

| Zadanie | Czas | Uwagi |
|---|---|---|
| 1. ChatGPT | 8 min | |
| 3. Perplexity | 8 min | |
| 4. NotebookLM | 10 min | Najważniejsze dla firmy z procedurami |
| 7. Claude Code | 10 min | |
| 9. Gamma | 8 min | |
| 2. Gemini, 6. Genie, 8. GitHub Copilot | 6 min razem | Tylko zrzuty ekranu i odpowiedź na pytanie kontrolne |
| Tabela różnic + pytania | 10 min | |

Zadanie 5 (MS Copilot) przenieś do Dnia 2, blok D „Copilot vs Claude". Tam zmieści się
w całości.

## Narzędzia

- ChatGPT — https://chatgpt.com
- Gemini — https://gemini.google.com
- Perplexity — https://www.perplexity.ai
- NotebookLM — https://notebooklm.google.com
- Microsoft 365 Copilot — https://m365.cloud.microsoft
- Databricks Genie — w przestrzeni roboczej Databricks (AI/BI Genie)
- Claude Code — https://claude.com/claude-code
- GitHub Copilot — https://github.com/features/copilot
- Gamma — https://gamma.app
