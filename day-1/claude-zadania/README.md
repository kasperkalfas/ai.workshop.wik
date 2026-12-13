# Zadania: Claude Czat — WiK Opole

## W skrócie

Jak założyć konto i rozmawiać z Claude w przeglądarce, podobnie jak z ChatGPT.
Uczymy się dobrze formułować prośby według prostego schematu: kim ma być AI, jaka
jest sytuacja, co ma zrobić i jakie są ograniczenia. Na koniec Claude sprawdza
przykładowy plik Excel i wyłapuje w nim błędy. Dodatkowe zadania do domu:
kalendarz, wyszukiwanie podróży, limity konta i własne „przepisy" dla Claude.

Zestaw ćwiczeń praktycznych do szkolenia AI dla Wodociągów i Kanalizacji w Opolu (WiK Opole) — praca z Claude Czat, uzupełnienie bloku „Narzędzia GenAI” (Dzień 1) i porównania Copilot vs Claude (Dzień 2).

**Miejsce w agendzie:** uzupełnienie bloku „Narzędzia GenAI” (Dzień 1) – dobre
praktyki promptowania i funkcje Claude Czat; materiał do porównania Copilot vs
Claude (Dzień 2). Pełna agenda: `../../agenda/Agenda_szkolenia.md`.

**Procesy w ćwiczeniach** (fikcyjne, wzorowane na pracy działu finansowego WiK):
**Proces 1** – raz w miesiącu koszty działów z systemu ERP trafiają do zestawienia
miesięcznego w Excelu; **Proces 2** – dane z zestawień miesięcznych trafiają do
zestawienia rocznego z prognozą kosztów dla banku i rady nadzorczej; **Proces 3** –
z zestawienia rocznego powstaje prezentacja dla zarządu i interesariuszy. Dane:
`day-1/materialy/` (`generuj_dane_wik.py` odtwarza pliki i wypisuje klucz).


Claude to asystent AI od firmy Anthropic – prowadzi rozmowę w naturalnym
języku (również po polsku), analizuje wgrane dokumenty i pomaga w pisaniu,
planowaniu oraz pracy z tekstem i arkuszami.

## Wymagania wstępne

- Przeglądarka internetowa i dostęp do [claude.ai](https://claude.ai).
- Adres e-mail lub konto Google do założenia konta.
- Ukończone 18 lat – tego wymaga regulamin usługi.

## Jak zacząć pracę z Claude

1. Wejdź na stronę [claude.ai](https://claude.ai).
2. Kliknij **"Sign up"** (Zarejestruj się), a jeśli masz już konto –
   **"Log in"** (Zaloguj się).
3. Wybierz sposób logowania:
   - **Kontem Google** – najszybciej, tym samym kontem co do Gmaila, albo
   - **adresem e-mail** – wtedy otrzymasz kod weryfikacyjny w wiadomości,
     który trzeba przepisać na stronie.
4. Po zalogowaniu zobaczysz pole do wpisania wiadomości na środku ekranu –
   to tutaj wpisujesz swoje pytania i polecenia.
5. Wpisz pierwszą wiadomość i naciśnij Enter. Nową rozmowę zaczniesz
   przyciskiem **"New chat"** (Nowa rozmowa); wcześniejsze rozmowy znajdziesz
   na liście po lewej stronie.

## ⚠️ Zasada bezpiecznego użycia danych (przypomnienie z bloku o danych)

We wszystkich zadaniach poniżej pracujemy wyłącznie na danych
**fikcyjnych/zanonimizowanych**, wzorowanych na realnych procesach firmy.
**Nie wklejaj i nie wgrywaj do Claude prawdziwych danych budżetowych z ERP
ani innych danych osobowych/poufnych firmy** bez pisemnej zgody
Zamawiającego – to wymóg umowy szkoleniowej, nie tylko dobra praktyka.

## Spis zadań — część główna (60 min)

1. [01 – Formuła P.K.Z.O.](01-formula-pkzo.md) *(ok. 20 min)* – budowanie
   skutecznych promptów: Persona, Kontekst, Zadanie, Ograniczenia, na
   przykładach z pracy firmy. Podstawa, z której korzystają kolejne
   zadania – nie pomijać.
2. [02 – Funkcje interfejsu Claude](02-funkcje-interfejsu.md) *(ok. 20 min)*
   – wgrywanie plików, Artifacts (tabele/dokumenty), styl odpowiedzi,
   pamięć, historia rozmów.
3. [03 – Bezpieczna analiza arkusza budżetowego](03-analiza-dokumentu-excel.md)
   *(ok. 20 min)* – Claude czyta fikcyjny plik Excel wzorowany na Procesie
   1, wykrywa typowe błędy z bloku o danych i przygotowuje podsumowanie. Najbliższe
   temu, co robi Claude Code na plikach.

To domyka część główną. Materiał dodatkowy poniżej to praca własna, nie na żywo.

## Pliki wsadowe

Wszystkie w [`../materialy/`](../materialy/), wygenerowane wcześniej jako
fikcyjne dane wzorowane na Procesie 1 – zgodnie z zasadą bezpieczeństwa
powyżej.

| Plik | Używany w | Zawartość | Rola w ćwiczeniu |
|---|---|---|---|
| [`zestawienie_przykladowe.xlsx`](../materialy/zestawienie_przykladowe.xlsx) | [Zadanie 2](02-funkcje-interfejsu.md) oraz [Zadanie 8](08-skille-z-internetu.md), Część 1 | 7 działów, wrzesień 2026, bez błędów | poznanie interfejsu (upload, Artifacts) na czystych danych; w zadaniu 8 – test zasady „formuły, nie wpisane wyniki" ze skilla `xlsx` (wiersz Razem) |
| [`zestawienie_miesieczne_PRZYKLAD.xlsx`](../materialy/zestawienie_miesieczne_PRZYKLAD.xlsx) | [Zadanie 3](03-analiza-dokumentu-excel.md), Część 1 (i punkt wyjścia do Części 3) | 9 wierszy (1 pusty), wrzesień 2026 | 3 celowe błędy z bloku o danych: pusty wiersz (5), niespójny format daty (wiersze 4 i 8: „2026-09", „09.2026" zamiast „wrzesień 2026"), scalona komórka Miesiąc (D9:D10) – klucz odpowiedzi dla prowadzącego |
| [`zestawienie_miesieczne_PODSUMOWANIE.xlsx`](../materialy/zestawienie_miesieczne_PODSUMOWANIE.xlsx) | [Zadanie 3](03-analiza-dokumentu-excel.md), Część 2; [Zadanie 7](07-skill-notatka-budzetowa.md); [Zadanie 8](08-skille-z-internetu.md), Część 3 | 10 działów, październik 2026, bez błędów | 7 z 10 działów przekracza plan (od +112 000 do +7 000 zł) – limit „max 6 wierszy" w prompcie P.K.Z.O. wymusza realny wybór i sortowanie; w zadaniu 7 testuje własny skill (próg istotności 5% / 20 000 zł), w zadaniu 8 – raport statusu ze skilla `internal-comms` |

Zadania **bez pliku wsadowego** (celowo): 1 (samo promptowanie), 4 i 5
(pracują na prywatnym kalendarzu / konektorach podróży), 6 (lektura +
sprawdzenie własnego planu). W Części 3 zadania 3 uczestnik **sam** psuje
kolejną komórkę w pliku `zestawienie_miesieczne_PRZYKLAD.xlsx` (np. kwota
jako tekst) i wgrywa zmodyfikowaną kopię – nie ma osobnego pliku na ten
krok.

## Materiał dodatkowy — do samodzielnej pracy po szkoleniu

Poniższe zadania pokazują, jak podłączyć do Claude własne, **prywatne**
usługi (Kalendarz, wyszukiwarki podróży), jak rozumieć plany i limity
(w tym plan Team, na którym pracuje WiK), jak zbudować własny skill do
cyklicznej notatki budżetowej i jak bezpiecznie korzystać z gotowych skilli
z internetu. Ciekawe i przydatne, ale **wykraczają poza zakres
60-minutowej części głównej** – nie omawiamy ich na żywo.

**Zanim podłączysz jakąkolwiek usługę:**

1. **Podłączaj wyłącznie własne, prywatne konta** – nigdy skrzynki/dysku/
   kalendarza służbowego firmy ani cudzego konta, bez pisemnej zgody i
   wiedzy IT/PNT. Ta sama zasada bezpieczeństwa danych z bloku o danych dotyczy
   integracji z usługami, nie tylko wklejanych plików.
2. **Przeczytaj ekran zgód** przy podłączaniu – zobaczysz tam, do czego
   dokładnie przyznajesz dostęp (ten sam mechanizm, co logowanie przez
   Google do innych aplikacji).
3. **Po zakończeniu pracy odłącz usługi**, jeśli ćwiczysz na komputerze,
   który nie jest Twój – patrz „Jak odłączyć usługę" niżej.

### Jak podłączyć / odłączyć usługę

- **Podłączanie:** w oknie rozmowy kliknij **"Search and tools"** (przy
  polu wiadomości) → **"Add connectors"** (albo wejdź na
  [claude.ai/customize/connectors](https://claude.ai/customize/connectors)),
  znajdź usługę i kliknij **"Connect"**, zaloguj się i zaakceptuj zakres
  uprawnień.
- **Odłączanie:** wejdź w **Ustawienia → Connectors** na
  [claude.ai](https://claude.ai) i kliknij **"Disconnect"** przy wybranej
  usłudze. Dodatkowo możesz cofnąć dostęp po stronie Google:
  [myaccount.google.com/permissions](https://myaccount.google.com/permissions).

### Spis zadań dodatkowych

4. [04 – Google Calendar](04-google-calendar.md) – sprawdzanie dostępności,
   tworzenie i modyfikowanie wydarzeń (spotkania zespołu budżetowego z
   działami).
5. [05 – Podróże: Booking.com i Kiwi.com](05-podroze-booking-kiwi.md) –
   wyszukiwanie lotów i noclegów, porównanie ofert; z rozróżnieniem od
   procedury delegacji służbowej.
6. [06 – Plany i limity](06-plany-i-limity.md) – darmowy Claude, plan Team
   WiK (miejsca Standard/Premium), Claude Code (CLI) i jego limity.
7. [07 – Własny skill: notatka o odchyleniach budżetowych](07-skill-notatka-budzetowa.md)
   – budowa własnego skilla od zera (próg istotności, dwa formaty:
   wewnętrzny i dla banku/rady nadzorczej); wymaga włączonego wykonywania kodu
   w Ustawieniach.
8. [08 – Gotowe skille z internetu](08-skille-z-internetu.md) – przegląd
   oficjalnego repozytorium Anthropic pod kątem przydatności w WiK
   (`xlsx`/`pptx`/`docx`/`pdf` – wbudowane, warto znać zasady;
   `internal-comms` – do instalacji), checklist bezpieczeństwa, instalacja
   `internal-comms`, test na fikcyjnym zestawieniu i **dostosowanie skilla
   do zasad WiK**. Najlepiej po zadaniu 7.

## Jak korzystać z tych plików

Każdy plik `.md` można otworzyć w dowolnym edytorze tekstu lub czytniku
Markdown. Uczestnicy zapisują swoje odpowiedzi bezpośrednio pod pytaniami w
sekcji "Notatki własne" na końcu każdego zadania.
