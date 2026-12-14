# Ćwiczenie: prezentacja z AI — Gamma, Gemini i Claude Code

> „AI robi szkic w minutę. Za każdą liczbę na slajdzie odpowiada człowiek.”

Jedna prezentacja dla zarządu, trzy narzędzia. Sprawdzamy, co każde robi dobrze, gdzie się myli
i ile pracy zostaje człowiekowi. Wersja tekstowa prezentacji `day-2-wik-C-prezentacje-z-ai.pptx`.

## Zadanie

| | |
|---|---|
| **Dane** | Notatka dyspozytora o awarii AW-2026-026 i rejestr 106 awarii z 2026 r. — w folderze `materialy/`: `notatka_dyspozytora.txt`, `awarie_2026.csv`. **Dane fikcyjne.** |
| **Polecenie** | Jedno dla wszystkich: 5 slajdów dla zarządu WiK o awariach sieci w 2026 r. (niżej). |
| **Trzy grupy** | Grupa 1 — Gamma, grupa 2 — Gemini, grupa 3 — Claude Code. Ok. 20 minut na pracę. |
| **Ocena** | Wspólna karta oceny: liczby, tytuły, czytelność, wygląd, poprawki i czas. |

Cel nie brzmi „kto zrobi najładniej”, tylko: **które narzędzie do jakiej pracy w WiK i ile poprawek
zostaje człowiekowi**.

Nie wklejamy prawdziwych danych WiK — ćwiczymy wyłącznie na danych fikcyjnych.

## Polecenie startowe — to samo w każdym narzędziu

```text
Przygotuj 5 slajdów dla zarządu przedsiębiorstwa wodociągowego.
Temat: awarie sieci wodociągowej w 2026 r.

Dane: tylko z załączonych plików — notatka dyspozytora
o awarii AW-2026-026 i rejestr awarii awarie_2026.csv.
Nie dodawaj liczb, których nie ma w plikach.

Slajdy: 1) tytuł, 2) awarie według stref i miesięcy,
3) awaria AW-2026-026 na osi czasu, 4) wnioski,
5) trzy decyzje dla zarządu.

Tytuł każdego slajdu to wniosek z liczbą.
Styl: spokojny, biało-niebieski, bez zdjęć stockowych.
Język: polski.
```

Pięć elementów dobrego polecenia do prezentacji:

| Element | W poleceniu |
|---|---|
| Odbiorca | zarząd — mało tekstu, decyzje |
| Źródło danych | tylko z plików, zakaz dopisywania |
| Struktura | liczba i kolejność slajdów |
| Tytuły | wniosek z liczbą, nie temat |
| Styl | kolory, bez zdjęć stockowych |

Najważniejsze zdanie: **„Nie dodawaj liczb, których nie ma w plikach.”**

## Trzy narzędzia

| | Gamma | Gemini | Claude Code |
|---|---|---|---|
| Gdzie | gamma.app | gemini.google.com → Canvas | terminal albo Cowork w aplikacji Claude |
| Co robi | gotowa, zaprojektowana prezentacja z tekstu w ok. minutę | slajdy w oknie czatu, eksport do Prezentacji Google | agent pisze program, który z danych buduje plik .pptx |
| Wynik | link, PowerPoint, PDF | Prezentacje Google → PowerPoint | plik PowerPoint (.pptx) |
| Najlepsze do | szybki szkic na spotkanie | firmy pracujące w Google Workspace | raporty powtarzane co miesiąc |

### Grupa 1 — Gamma

1. **Zaloguj się na gamma.app.** Konto firmowe (plan Business) albo darmowe — 400 kredytów na start.
2. **Utwórz nowy → Wklej tekst** (*Create new → Paste in text*). Wklej polecenie i treść notatki;
   plik CSV — opcja importu pliku.
3. **Ustaw format:** prezentacja, 16:9, 5 kart, język polski.
4. **Popraw konspekt przed generowaniem.** Poprawka konspektu nie zużywa kredytów na slajdy.
5. **Wybierz motyw i generuj.** Po ok. minucie gotowe slajdy. Poprawki: *Edit with AI* na karcie lub ręcznie.
6. **Eksportuj:** menu „…” → *Export* → PowerPoint albo PDF. Albo wyślij link.

Na co uważać:
- Sprawdź każdą liczbę z notatką i CSV — Gamma lubi dopisać statystyki i ikony.
- Gamma liczy na kartach, nie slajdach: po eksporcie do PowerPointa układ może się przesunąć.
- Każde generowanie i poprawka AI zużywa kredyty.
- Darmowy plan: logo Gamma na slajdach. Dane firmy tylko w planie Business.

### Grupa 2 — Gemini

1. **Otwórz gemini.google.com.**
2. **Narzędzia → Canvas** — okno obok czatu, w którym Gemini buduje dokument lub slajdy.
3. **Dodaj pliki i wklej polecenie:** przycisk „+” → notatka i plik CSV, potem polecenie startowe.
4. **Przejrzyj slajdy w podglądzie.** Poprawki piszesz w czacie: „Na slajdzie 2…”.
5. **Eksportuj do Prezentacji** — przycisk w prawym górnym rogu podglądu, plik trafia na Dysk Google.
6. **Dokończ w Prezentacjach Google:** ręczne poprawki, potem Plik → Pobierz → Microsoft PowerPoint (.pptx).

Na co uważać:
- Konto firmowe Workspace: dane nie służą do trenowania.
- Konto prywatne: rozmowy mogą czytać ludzie, a Google uczy na nich modele. Do danych WiK tylko konto firmowe.
- Wykresy z CSV sprawdź — Gemini potrafi zaokrąglić lub pominąć miesiąc.
- W Prezentacjach Google jest też osobna funkcja Gemini: „Pomóż mi utworzyć prezentację”.

### Grupa 3 — Claude Code

1. **Przygotuj folder** z notatką, plikiem CSV i szablonem WiK (.potx), jeśli jest.
2. **Uruchom Claude Code w tym folderze:** w terminalu `claude`. Bez terminala: Cowork w aplikacji Claude.
3. **Wklej polecenie i dopisz wymagania:**
   „Użyj skilla pptx. Wykresy natywne z pliku CSV. Styl jak w szablonie WiK.”
4. **Zatwierdzaj kroki.** Claude pyta o zgodę na zapis plików i polecenia — czytaj, zanim klikniesz.
5. **Odbierz plik .pptx.** Claude buduje plik, sam ogląda slajdy i poprawia nakładające się elementy.
6. **Poprawiaj zdaniami:** „Slajd 2: wykres słupkowy według stref.” Powstaje nowa wersja pliku.

Dlaczego warto:
- Wykresy to prawdziwe wykresy PowerPointa — można je edytować.
- Najwierniejszy wygląd firmowy: działa na szablonie .potx.
- Program zostaje w folderze: w przyszłym miesiącu ten sam raport z nowymi danymi w minutę.
- Najwolniejszy start (kilka minut); wymaga planu Pro, Max lub Team.

Interfejsy zmieniają się często — stan na grudzień 2026.

## Karta oceny — wypełnia każda grupa

| Kryterium | Co sprawdzamy | 0–2 pkt |
|---|---|---|
| Liczby zgodne z danymi | Każda liczba ma źródło w notatce lub CSV. Żadnej dopisanej. | |
| Tytuły to wnioski | Z tytułu wiadomo, co z tego wynika, np. „Północ: najwięcej awarii, 32 z 106”. | |
| Czytelność dla zarządu | Mało tekstu, jeden wniosek na slajd, decyzje na końcu. | |
| Wygląd | Spójny, spokojny, bez stockowych zdjęć. Pasuje do WiK. | |
| Poprawki i czas | Ile poprawek było potrzebnych do wersji, którą pokażemy zarządowi? | |

0 — nie spełnia · 1 — częściowo · 2 — w pełni. Maksymalnie 10 punktów.

Najpierw oceniacie swój wynik, potem zamieniacie się i oceniacie wynik innej grupy.

## Pięć pułapek prezentacji z AI

1. **Zmyślone liczby** — ikony z „+35%” i statystyki, których nie ma w danych. Najczęstszy błąd.
2. **Ładne, ale puste** — tytuły-tematy zamiast wniosków. Zarząd nie wie, czego się od niego oczekuje.
3. **Dane na zewnątrz** — plik trafia do dostawcy. Konta prywatne i darmowe: tylko dane publiczne lub fikcyjne.
4. **Obrazy z AI** — grafiki udające zdjęcia z naszej sieci. Na slajdach dla rady: tylko prawdziwe lub wyraźnie opisane.
5. **Eksport rozjeżdża układ** — po przejściu do PowerPointa sprawdź każdy slajd: czcionki, wykresy, ucięte teksty.

**Zasada:** przed pokazaniem zarządowi ktoś z imienia i nazwiska sprawdza każdą liczbę ze źródłem.

## Zapamiętaj

1. **AI robi szkic, człowiek podpisuje.** Za każdą liczbę na slajdzie odpowiada osoba, która go pokazuje.
2. **Polecenie decyduje o wyniku.** Odbiorca, źródło danych, struktura, tytuły-wnioski, styl.
3. **Narzędzie do zadania.** Gamma — szybki szkic. Gemini — firma w Google. Claude Code — powtarzalny raport z danych.
