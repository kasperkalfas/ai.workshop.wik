# Zadania: Claude Code i Cowork — materiał dodatkowy

## W skrócie

Poznajemy wersję Claude, która działa bezpośrednio na plikach w komputerze, a nie
tylko w oknie czatu. Claude sam znajduje pliki, porządkuje foldery, zmienia nazwy
i zestawia dane z kilku plików. Przed każdą zmianą pyta o zgodę. Zadania są
krótkie, po 5–10 minut.

Materiał dodatkowy do szkolenia AI dla Wodociągów i Kanalizacji w Opolu
(WiK Opole, prowadzący: Kasper Kalfas) – do pracy własnej.

**Procesy w ćwiczeniach** (fikcyjne, wzorowane na pracy działu finansowego WiK):
**Proces 1** – raz w miesiącu koszty działów z systemu ERP trafiają do zestawienia
miesięcznego w Excelu; **Proces 2** – dane z zestawień miesięcznych trafiają do
zestawienia rocznego z prognozą kosztów dla banku i rady nadzorczej; **Proces 3** –
z zestawienia rocznego powstaje prezentacja dla zarządu i interesariuszy. Dane:
`day-1/materialy/` (`generuj_dane_wik.py` odtwarza pliki i wypisuje klucz).


**Miejsce w agendzie:** poza głównymi blokami – praca własna dla osób, które
chcą zobaczyć AI działające na plikach. Nawiązuje do bloku „Narzędzia GenAI”
(Dzień 1, kategoria „Automatyzacja i agenci”). Pełna agenda:
`../../agenda/Agenda_szkolenia.md`.
- Zadania 1–5: Cowork i wtyczka Claude in Chrome.
- Zadania 6–19: Claude Code – pierwszy kontakt (ok. 60 min).

> Zasada bezpieczeństwa danych: wszystkie ćwiczenia robimy na danych
> fikcyjnych. Do narzędzi AI nie trafiają dane klientów WiK ani dane o sieci
> i obiektach (schematy, SCADA).

## Materiał wprowadzający (do samodzielnej pracy)

Każde zadanie = krótki wstęp + kroki z gotowymi poleceniami w ramkach
+ „Sprawdź". Łącznie ok. 70 min.

1. [01 – Czym jest Claude Cowork i jak go zainstalować](01-czym-jest-cowork.md) *(15 min)*
2. [02 – Czym jest Claude Code i czym różni się od zwykłego chatbota?](02-czym-jest-claude-code.md) *(10 min)*
3. [03 – Wtyczka Claude in Chrome – instalacja i uprawnienia](03-wtyczka-chrome.md) *(15 min)*
4. [04 – Wtyczka Claude in Chrome razem z Cowork – praktyka](04-wtyczka-i-cowork-razem.md) *(15 min)*
5. [05 – Wyszukiwanie w sieci – informacje o WiK Opole](05-wyszukiwanie-o-wik.md) *(15 min)*

## Checklista: Zadania 6–19 (ok. 60 min)

### Przed startem

- [ ] **[06 – Instalacja Claude Code CLI](06-instalacja-claude-code-cli.md)**
      *(ok. 5 min)* — do zrobienia wcześniej, samodzielnie albo z pomocą
      IT WiK, żeby nie zajmować tym czasu w trakcie zajęć.
- [ ] **Folder startowy** — skopiować **całe** `../materialy/`
      do `C:\Szkolenie\dzien-1\praca\` (jedno miejsce na wszystkie pliki ćwiczeń). Zadania 7–15 idą w podfolderze
      `test-claude-code/` – jeden folder, bez resetowania; zawartość i klucz
      odpowiedzi: [`../materialy/test-claude-code/README.md`](../materialy/test-claude-code/README.md).

### Część A: Czym różni się Claude Code od czatu — demo na żywo (~31 min)

- [ ] **[07 – Pierwszy kontakt z terminalem Claude Code](07-pierwszy-kontakt-terminal.md)** *(5 min)*
- [ ] **[08 – Claude Code „widzi" pliki bez wgrywania](08-claude-code-widzi-pliki.md)** *(6 min)*
- [ ] **[09 – To samo zadanie w czacie i w Claude Code – porównanie na żywo](09-czat-vs-claude-code-live.md)** *(8 min)*
- [ ] **[10 – Claude Code zawsze pyta o zgodę przed zmianą](10-zgoda-przed-zmiana.md)** *(6 min)*
- [ ] **[11 – Pierwsza automatyzacja – jedno polecenie zamiast wielu kliknięć](11-pierwsza-automatyzacja.md)** *(6 min)*

### Część B: Podstawowa nawigacja w Windows z AI (~34 min)

- [ ] **[12 – Gdzie jestem? – nawigacja po folderach przez rozmowę](12-gdzie-jestem-nawigacja.md)** *(5 min)*
- [ ] **[13 – Porządkowanie plików – tworzenie folderów i segregacja](13-porzadkowanie-folderow.md)** *(7 min)*
- [ ] **[14 – Szukanie pliku w gąszczu folderów](14-szukanie-pliku.md)** *(6 min)*
- [ ] **[15 – Podgląd wielu plików naraz](15-podglad-wielu-plikow.md)** *(7 min)*
- [ ] **[16 – Podsumowanie zestawu – Wasz własny pomysł na automatyzację](16-most-do-dnia-2.md)** *(9 min)*

**Suma Część A + Część B: ok. 65 min** (jeśli czasu zabraknie, zadanie 16 można skrócić do samego
podsumowania, bez pełnego ćwiczenia na własnym przykładzie).

### Do pogłębienia — mechanika CLI

- [ ] **[17 – Polecenia specjalne (/) w Claude Code](17-polecenia-specjalne.md)** *(6 min)*
- [ ] **[18 – Tryby pracy – pytaj / akceptuj automatycznie / tylko planuj](18-tryby-pracy.md)** *(7 min)*
- [ ] **[19 – CLAUDE.md – pamięć projektu](19-claude-md-pamiec-projektu.md)** *(7 min)*

## Jak korzystać z tych plików

Każdy plik `.md` można otworzyć w dowolnym edytorze tekstu lub czytniku
Markdown. Zadania 6–19 są pomyślane jako krótkie, demo lub pracę własną
— zaznaczaj checklistę powyżej, żeby pilnować tempa.
