# Zadania: Claude Code i Cowork — Dzień 1

## W skrócie

Poznajemy wersję Claude, która działa bezpośrednio na plikach w komputerze, a nie
tylko w oknie czatu. Claude sam znajduje pliki, porządkuje foldery, zmienia nazwy
i zestawia dane z kilku plików. Przed każdą zmianą pyta o zgodę. Zadania są
krótkie, po 5–10 minut.

Materiały do szkolenia „Wykorzystanie systemu AI Claude we współpracy z
Excel, PowerPoint oraz automatyzacja zadań" (Urząd Miejski w Opolu,
prowadzący: Kasper Kalfas).

**Miejsce w agendzie:**
- Zadania 1–5: materiał wprowadzający o Cowork i wtyczce Claude in Chrome
  (do samodzielnej pracy, poza blokami na żywo).
- Zadania 6–19: **Blok D (60 min): Claude Code – pierwszy kontakt**.
  Pełna agenda: `../../agenda/Agenda_szkolenia.md`.

> Zasada bezpieczeństwa danych z Bloku B/C obowiązuje też tutaj: wszystkie
> ćwiczenia na plikach robimy na danych fikcyjnych/zanonimizowanych, nigdy
> na realnych danych osobowych/poufnych Urzędu bez pisemnej zgody
> Zamawiającego (`CLAUDE.md`, sekcja o bezpieczeństwie danych).

## Materiał wprowadzający (do samodzielnej pracy)

Każde zadanie = krótki wstęp + kroki z gotowymi poleceniami w ramkach
+ „Sprawdź". Łącznie ok. 70 min.

1. [01 – Czym jest Claude Cowork i jak go zainstalować](01-czym-jest-cowork.md) *(15 min)*
2. [02 – Czym jest Claude Code i czym różni się od zwykłego chatbota?](02-czym-jest-claude-code.md) *(10 min)*
3. [03 – Wtyczka Claude in Chrome – instalacja i uprawnienia](03-wtyczka-chrome.md) *(15 min)*
4. [04 – Wtyczka Claude in Chrome razem z Cowork – praktyka](04-wtyczka-i-cowork-razem.md) *(15 min)*
5. [05 – Wyszukiwanie w sieci – informacje o Urzędzie Miejskim w Opolu](05-wyszukiwanie-o-urzedzie.md) *(15 min)*

## Checklista: Zadania 6–19 (Blok D, 60 min)

### Przed Blokiem D

- [ ] **[06 – Instalacja Claude Code CLI](06-instalacja-claude-code-cli.md)**
      *(ok. 5 min)* — do zrobienia wcześniej, samodzielnie albo z pomocą
      IT Urzędu, żeby nie zajmować tym czasu w trakcie bloku.
- [ ] **Folder startowy** — skopiować **całe** `../claude-code-cli/materialy/`
      do `C:\Szkolenie\dzien-1\praca\` (to samo jedno miejsce, z którego
      korzysta ścieżka Excel/procesy). Zadania 7–15 idą w podfolderze
      `test-claude-code/` – jeden folder, bez resetowania; zawartość i klucz
      odpowiedzi: [`../claude-code-cli/materialy/test-claude-code/README.md`](../claude-code-cli/materialy/test-claude-code/README.md).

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
- [ ] **[16 – Podsumowanie Bloku D – Wasz własny pomysł na automatyzację](16-most-do-dnia-2.md)** *(9 min)*

**Suma Część A + Część B: ok. 65 min** (mały margines ponad 60-minutowy
blok — jeśli czasu zabraknie, zadanie 16 można skrócić do samego
podsumowania, bez pełnego ćwiczenia na własnym przykładzie).

### Materiał dodatkowy — mechanika CLI (poza Blokiem D, do pogłębienia)

- [ ] **[17 – Polecenia specjalne (/) w Claude Code](17-polecenia-specjalne.md)** *(6 min)*
- [ ] **[18 – Tryby pracy – pytaj / akceptuj automatycznie / tylko planuj](18-tryby-pracy.md)** *(7 min)*
- [ ] **[19 – CLAUDE.md – pamięć projektu](19-claude-md-pamiec-projektu.md)** *(7 min)*

## Jak korzystać z tych plików

Każdy plik `.md` można otworzyć w dowolnym edytorze tekstu lub czytniku
Markdown. Zadania 6–19 są pomyślane jako krótkie, prowadzone na żywo demo
— zaznaczaj checklistę powyżej w trakcie zajęć, żeby pilnować tempa
Bloku D.
