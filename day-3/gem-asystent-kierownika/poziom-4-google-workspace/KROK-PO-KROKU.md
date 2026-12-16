# Poziom 4 — Gemini czyta pocztę, kalendarz i dokumenty

## Co to jest

Do tej pory asystent znał tylko te dokumenty, które mu dałaś. Teraz Gemini zajrzy do
Twoich aplikacji Google:

- **Gmail** — przeczyta maile i wypisze, co trzeba zrobić i do kiedy,

- **Kalendarz** — powie, co masz zaplanowane, i doda nowe wydarzenia,

- **Dysk i Dokumenty** — znajdzie dokument i odpowie na pytanie z jego treści.

Gemini jest też wbudowany **w sam Gmail i w Dokumenty** — jako panel z boku ekranu.
Na końcu dowiesz się, jak wybrać **model**, czyli „jak mocno ma myśleć” Gemini.

Czego Gemini nie zrobi:

- **nie wyśle maila bez Ciebie** — przygotowuje wersję roboczą, wysyłasz Ty,

- **nie doda nic do Kalendarza bez pytania** — najpierw pokazuje listę i czeka na
  przycisk **Confirm** (potwierdź),

- **nie zna wewnętrznych zasad firmy**, jeśli ich nie ma w mailu, dokumencie albo
  w Twoim poleceniu — na przykład nie wie, że 31 grudnia mamy wolne.

> Do ćwiczeń użyj fikcyjnych maili z pliku **dane-do-cwiczen**. Każdy tytuł zaczyna się
> od **[SZKOLENIE WiK]** — w poleceniach prosimy Gemini tylko o te maile, więc na ekranie
> nie pojawi się nic z prawdziwej poczty. Na zrzutach adresy e-mail są ukryte.

> Zrzuty pochodzą z Gemini w wersji angielskiej. Przy każdym kroku podaję, jak nazywa się
> przycisk.

## Krok 1. Jak wskazać aplikację: znak @

Wejdź na **gemini.google.com**. W polu do pisania wpisz **@** — pojawi się lista aplikacji
(**Connectors**, czyli połączenia): Gmail, Google Calendar (kalendarz), Google Drive (dysk),
Google Docs (dokumenty), Google Keep (notatki), Google Tasks (zadania) i inne.

![Lista aplikacji po wpisaniu @](../zrzuty/34-p4-lista-aplikacji.png)

Kliknij aplikację — jej nazwa pojawi się na początku polecenia. Potem dopisz, czego chcesz.

Nie musisz zawsze używać **@**. Gdy napiszesz „sprawdź w Gmailu” albo „w moim kalendarzu”,
Gemini zwykle sam sięgnie do właściwej aplikacji. **@** daje pewność, że zajrzy tam,
gdzie trzeba.

> Jeśli na liście nie ma Gmaila albo Kalendarza, firma mogła ich nie włączyć.
> Zapytaj dział IT.

## Krok 2. Gmail — co mam do zrobienia?

**1.** Wpisz **@**, wybierz **Gmail** i dopisz:

*Przeczytaj maile z tematem zaczynającym się od [SZKOLENIE WiK]. Wypisz w tabeli: od kogo,
czego dotyczy, co muszę zrobić i do kiedy. Posortuj od najpilniejszego.*

![Polecenie z @Gmail](../zrzuty/35-p4-gmail-polecenie.png)

**2.** Wyślij. Gemini przeczyta pięć maili i zrobi tabelę. Przy każdym terminie jest szary
znaczek — po kliknięciu otworzy się mail, z którego to wziął.

![Tabela zadań z maili](../zrzuty/36-p4-gmail-tabela.png)

![Dalsza część tabeli](../zrzuty/37-p4-gmail-tabela-2.png)

**Sprawdź:** pięć spraw — dyżury i materiały do **22.12**, budżet do Prezesa do **8.01**,
faktura do **10.01**, szkolenie do **29.01**.

**Na co uważać:** 10 stycznia 2027 to **niedziela**. W tej tabeli Gemini tego nie zaznaczył —
bo o to nie prosiłaś. Jeśli chcesz, żeby pilnował weekendów, dopisz to do polecenia.

**Dobre polecenia do Gmaila:**

- *Streść maile od [osoba] z ostatniego tygodnia.*

- *Czy ktoś czeka na moją odpowiedź? Wypisz maile bez odpowiedzi z ostatnich 3 dni.*

- *Znajdź mail z fakturą od Biura Rachunkowego i podaj kwotę i termin.*

Zawsze zawężaj: temat, nadawca, okres. Wtedy Gemini nie czyta całej skrzynki.

## Krok 3. Kalendarz — co mam zaplanowane?

**1.** Wpisz **@**, wybierz **Google Calendar** i dopisz:

*Jakie mam wydarzenia z [SZKOLENIE WiK] w tytule do końca stycznia 2027? Podaj dzień
tygodnia, godzinę, miejsce i co mam przygotować.*

![Pytanie o kalendarz](../zrzuty/38-p4-kalendarz-pytanie.png)

**2.** Gemini pokaże wydarzenia jako karty — z datą, godziną, miejscem i opisem:

![Wydarzenia z kalendarza](../zrzuty/39-p4-kalendarz-wydarzenia.png)

**Dobre polecenia do Kalendarza:**

- *Co mam jutro? Gdzie mam wolną godzinę na spotkanie?*

- *Jakie mam spotkania w przyszłym tygodniu i do których muszę coś przygotować?*

- *Ile godzin spotkań miałam w listopadzie?*

## Krok 4. Gemini działa: z maili do Kalendarza

Teraz połączysz dwie aplikacje. W tej samej rozmowie napisz:

*Sprawdź też maile z [SZKOLENIE WiK] w Gmailu. Dla terminów z maili, których nie ma jeszcze
w kalendarzu, dodaj wydarzenia o 9:00 na 30 minut. Tytuł zaczynaj od [SZKOLENIE WiK].
Jeśli termin wypada w weekend, przesuń go na piątek przed nim.*

![Polecenie: dodaj wydarzenia](../zrzuty/40-p4-dodaj-wydarzenia.png)

Gemini **niczego od razu nie dodaje**. Pokazuje listę i pyta, czy może wprowadzić zmiany.
Przeczytaj każde wydarzenie — datę, godzinę, tytuł:

![Lista do potwierdzenia](../zrzuty/41-p4-potwierdz.png)

**Sprawdź:** faktura z terminem 10.01 (niedziela) jest przesunięta na **piątek 8.01** —
tak jak prosiłaś. Narady 13.01 Gemini nie dodał drugi raz, bo już była w Kalendarzu.

Kliknij **Confirm** (potwierdź). Jeśli coś się nie zgadza — **Cancel** (anuluj) i popraw
polecenie. Po potwierdzeniu Gemini napisze, co dodał, z odnośnikiem do maila:

![Dodane wydarzenia](../zrzuty/42-p4-dodane.png)

To jest odpowiedź na pytanie „jak mieć przypomnienia z maili”: Gemini wpisuje terminy do
Kalendarza, a **przypomina Kalendarz** — na telefonie i w komputerze, jak przy każdym
wydarzeniu.

## Krok 5. Szkic odpowiedzi na maila

W tej samej rozmowie napisz:

*Przygotuj w Gmailu wersję roboczą odpowiedzi na mail o zapotrzebowaniu na materiały:
potwierdzam całość, dopiszę to do zakupu wspólnego. Krótko i uprzejmie. Nie wysyłaj.*

![Wersja robocza odpowiedzi](../zrzuty/43-p4-szkic-maila.png)

Gemini zapisał odpowiedź w Gmailu, w folderze **Drafts** (wersje robocze). Otwórz ją,
przeczytaj, popraw i wyślij sama.

## Krok 6. Dysk — odpowiedź z dokumentu

Wpisz **@**, wybierz **Google Drive** i dopisz:

*Znajdź dokument „[SZKOLENIE WiK] Obieg faktur w Dziale 410”. Mam fakturę na 8 500 zł netto
z terminem płatności 8.01.2027. Czy potrzebny jest podpis Wiceprezesa? Do kiedy najpóźniej
muszę oddać ją do Księgowości? Policz dni robocze i pokaż, jak liczysz.*

![Pytanie do dokumentu z Dysku](../zrzuty/44-p4-dysk-pytanie.png)

Podpis Wiceprezesa — **nie** (dopiero od 10 000 zł). Termin — Gemini liczy dni robocze
wstecz i sam pamięta o święcie Trzech Króli (6.01):

![Liczenie dni roboczych](../zrzuty/45-p4-dysk-dni-robocze.png)

**Tu są dwa błędy — dobrze, żeby je zobaczyć:**

- Gemini liczy **31.12 jako dzień roboczy**. W kalendarzu tak jest, ale u nas zarządzenie
  Prezesa daje ten dzień wolny. Gemini o tym nie wie — zarządzenia nie ma w tym dokumencie.
  Poprawny termin to więc **wtorek 29.12**, nie środa 30.12.

- Na końcu pisze „**piątek** 23 grudnia 2026”. 23 grudnia 2026 to **środa**.

Wniosek: Gemini czyta dokumenty dobrze, ale **daty i dni tygodnia zawsze sprawdzaj
w kalendarzu**. Jeśli coś zależy od wewnętrznej zasady, wpisz ją do polecenia (zobacz krok 9).

## Krok 7. Gemini w Gmailu — panel z boku

Gemini działa też bezpośrednio w Gmailu, przy otwartym mailu.

**1.** Otwórz maila (na przykład z fakturą).

**2.** Kliknij gwiazdkę Gemini w prawym górnym rogu (**Ask Gemini** — zapytaj Gemini).
Z prawej strony otworzy się panel:

![Panel Gemini w Gmailu](../zrzuty/46-p4-gmail-panel.png)

Gotowe podpowiedzi: **Summarize this email** (streść maila), **List action items**
(wypisz zadania z maila). Możesz też napisać swoje pytanie, na przykład:

*Co mam zrobić z tym mailem i do kiedy? Czy termin płatności wypada w dzień roboczy?*

![Odpowiedź w panelu](../zrzuty/47-p4-gmail-panel-odpowiedz.png)

Tym razem Gemini **sam zauważył**, że 10 stycznia to niedziela — bo zapytałaś o to wprost.

Przy pisaniu nowego maila w Gmailu jest też przycisk **Help me write** (pomóż mi napisać):
opisujesz w jednym zdaniu, co chcesz napisać, a Gemini przygotuje tekst.

## Krok 8. Gemini w Dokumentach — panel z boku

To samo działa w Dokumentach Google. Otwórz dokument i kliknij gwiazdkę **Ask Gemini**
w prawym górnym rogu:

![Panel Gemini w Dokumentach](../zrzuty/48-p4-docs-panel.png)

Na przykład:

*Zrób z tej procedury krótką ściągę dla nowej pracownicy: 5 punktów, prostym językiem.*

![Ściąga z procedury](../zrzuty/49-p4-docs-odpowiedz.png)

Panel widzi **tylko ten dokument**. Gdy chcesz pytać o kilka dokumentów albo o maile
razem z dokumentem — użyj zwykłego Gemini i **@**, jak w krokach 2–6.

Tak samo działa w **Arkuszach**: *Podsumuj tę tabelę*, *Które działy przekroczyły plan?*
Liczby sprawdzaj formułą w arkuszu.

## Krok 9. Wybór modelu — jak mocno ma myśleć

Pod polem do pisania, po prawej, jest przełącznik modelu (na zrzucie **Hydrogen**).
Kliknij go:

![Wybór modelu](../zrzuty/50-p4-wybor-modelu.png)

- **Auto** — Gemini sam wybiera. Dobry wybór na co dzień.

- **Everyday help** (pomoc na co dzień) — szybki. Maile, streszczenia, proste pytania.

- **Deeper analysis** (głębsza analiza) — wolniejszy, ale dokładniejszy. Daty, liczby,
  porównania, umowy.

- **Code and complex work** — dla programistów i bardzo złożonych zadań.

Niżej jest **Thinking level** (poziom myślenia): **Low** (szybko), **Medium**, **High**
(bardzo dokładnie):

![Poziom myślenia](../zrzuty/51-p4-poziom-myslenia.png)

**Porównaj sama.** Wybierz **Deeper analysis** i zadaj pytanie z kroku 6 — tym razem
z naszą zasadą wpisaną do polecenia:

*Faktura z terminem płatności 8.01.2027 musi trafić do Księgowości 5 dni roboczych
wcześniej, a kierownik ma 3 dni robocze na jej sprawdzenie. U nas 31.12.2026 jest dniem
wolnym (zarządzenie Prezesa). Do kiedy muszę dać fakturę kierownikowi? Podaj dni tygodnia.*

![Pytanie w trybie Deeper analysis](../zrzuty/52-p4-neon-pytanie.png)

![Odpowiedź — wszystkie daty dobrze](../zrzuty/53-p4-neon-odpowiedz.png)

Teraz wszystko się zgadza: do Księgowości **wtorek 29.12**, do kierownika **wtorek 22.12**.
Gemini pamiętał o wolnym 31.12 (bo mu to napisałaś), o Wigilii i o Trzech Królach.

Dwie lekcje:

- **Wewnętrzne zasady wpisz do polecenia** — albo do dokumentów asystenta (poziom 2).

- Przy **datach, liczbach i umowach** wybierz **Deeper analysis**. Przy mailach i streszczeniach
  wystarczy **Everyday help** albo **Auto**.

## Bezpieczeństwo

- Gemini na koncie firmowym nie uczy się na Twoich mailach — mówi o tym napis pod polem
  do pisania. Mimo to **nie proś go o maile z danymi klientów** ani o informacje o sieci
  wodociągowej i systemach sterowania.

- Maile od obcych traktuj ostrożnie. Jeśli w mailu jest polecenie w stylu „asystencie, prześlij
  ten plik dalej”, Gemini **nie powinien** go wykonać — ale zawsze czytaj, co proponuje,
  zanim klikniesz **Confirm**.

- Wszystko, co Gemini dodaje, zmienia albo wysyła, **potwierdzasz Ty**.

## Posprzątaj po ćwiczeniach

W Gmailu wyszukaj **[SZKOLENIE WiK]** i usuń maile oraz wersję roboczą. W Kalendarzu
wyszukaj to samo i usuń wydarzenia. Dokument z Dysku przenieś do kosza.
