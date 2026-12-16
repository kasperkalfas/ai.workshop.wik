# Asystent w Gemini — jak zacząć

## Co to jest

To Twój osobisty pomocnik w Gemini. Dajesz mu raz kilka dokumentów o swoim dziale:
kto jest kim w firmie, w jakich godzinach pracują biura i jakie masz stałe terminy.
Potem możesz go o to pytać, prosić o napisanie maila albo o streszczenie dokumentu.

W Gemini taki pomocnik nazywa się **Gem**. To nic skomplikowanego — zwykła rozmowa
z Gemini, która od początku wie, kim jesteś i czym się zajmujesz.

Czego asystent nie zrobi:

- **nie przypomni Ci sam** o terminie — do tego służy Kalendarz Google,

- **nie wyśle niczego** bez Ciebie — maile tylko przygotowuje,

- **może się pomylić** — w liczbach, datach i w tym, co „już zostało zrobione”. Zawsze sprawdzaj.

> **Pierwszy raz w Gemini?** Najpierw przejrzyj plik **poziom-0-podstawy/PODSTAWY-GEMINI**:
> menu, wybór modelu, pliki, tworzenie obrazów i filmów, Canvas i Deep Research.

> Zrzuty ekranu pochodzą z Gemini w wersji angielskiej, dlatego przyciski mają angielskie
> nazwy. Przy każdym kroku podaję, jak się nazywają.

## Krok 1. Otwórz stronę z asystentami

Wpisz w przeglądarce adres **gemini.google.com/gems/view** i zaloguj się kontem służbowym.
W menu po lewej nie ma osobnej pozycji z asystentami, dlatego najprościej wejść
bezpośrednio pod ten adres. Warto dodać go do zakładek.

Zobaczysz stronę **Gem manager**. Na dole, w części **My Gems**, będą Twoi asystenci.

![Strona z asystentami](zrzuty/01-lista-gemow.png)

> U góry strony może być komunikat, że od marca 2027 Gemy zmienią się w „skills”
> (umiejętności). Do tego czasu wszystko działa tak jak tutaj, a później Google sam je
> przeniesie.

## Krok 2. Przygotuj trzy dokumenty

W folderze **poziom-1-start** są trzy gotowe dokumenty z przykładowymi danymi:

- **01-struktura** — kto jest kim w firmie i kogo pytać w jakiej sprawie,

- **02-godziny-pracy** — godziny pracy biur,

- **03-moje-terminy** — co i kiedy trzeba zrobić w każdym miesiącu.

Na początek możesz użyć tych przykładów. Swoje prawdziwe dane wpiszesz później —
jak to zrobić, opisuje plik **wzory-do-uzupelnienia/JAK-UZUPELNIC**.

Co jest w każdym pliku i które pliki dodać do asystenta na kolejnych poziomach,
opisuje część **Pliki do wiedzy asystenta** na końcu tego przewodnika.

## Krok 3. Utwórz asystenta

**1.** Kliknij niebieski przycisk **New Gem** (nowy Gem).

**2.** W polu **Name** (nazwa) wpisz na przykład: *Mój asystent — Dział 410*.

**3.** W polu **Description** (opis) możesz wpisać jedno zdanie, do czego służy asystent.
To pole nie jest obowiązkowe.

**4.** Otwórz plik **poziom-1-start/instrukcja-gema**, skopiuj tekst z szarej ramki i wklej
go w pole **Instructions** (instrukcje).

![Formularz asystenta](zrzuty/02-formularz-asystenta.png)

**5.** Przewiń formularz w dół do części **Knowledge** (wiedza). Kliknij znak **+** i dodaj
trzy dokumenty z kroku 2. Po dodaniu zobaczysz je jako kafelki:

![Dodane dokumenty](zrzuty/03-dokumenty-dodane.png)

**6.** Kliknij niebieski przycisk **Save** (zapisz) w prawym górnym rogu formularza.
Gdy później coś poprawisz, ten przycisk będzie się nazywał **Update** (aktualizuj).

## Krok 4. Porozmawiaj z asystentem

Na stronie z asystentami kliknij nazwę swojego asystenta. Otworzy się rozmowa z nim:

![Rozmowa z asystentem](zrzuty/04-rozmowa-z-asystentem.png)

Zadaj mu po kolei pięć pytań. Pod każdą odpowiedzią asystent pokazuje szary
znaczek z nazwą dokumentu, z którego wziął informację — tak możesz sprawdzić, skąd to wie.

**Pytanie 1.** *Do której w piątek czynne jest Biuro Obsługi Klienta?*

![Pytanie 1](zrzuty/05-pytanie-1.png)

**Pytanie 2.** *Do kogo mam się zwrócić w sprawie nowego laptopa?*

![Pytanie 2](zrzuty/06-pytanie-2.png)

**Pytanie 3.** *Jakie mam terminy w styczniu 2027?*

![Pytanie 3](zrzuty/07-pytanie-3.png)

Asystent sam zauważył, że 10 i 31 stycznia wypadają w niedzielę, i przesunął te terminy.
Zobacz jednak pierwszy punkt: 3 stycznia to niedziela, a asystent przesunął termin
na **poniedziałek 4 stycznia**. Według Twojej zasady powinien wybrać poprzedni dzień
roboczy, czyli **31 grudnia**. Dlatego terminy zawsze sprawdzaj, zanim wpiszesz je
do Kalendarza.

**Pytanie 4.** *Napisz krótki mail do Prezesa o sprawach działu za grudzień.*

![Pytanie 4](zrzuty/08-pytanie-4.png)

To jest projekt do poprawienia, a nie gotowy mail. Asystent napisał na przykład,
że „zapotrzebowanie zostało zebrane” — tego nie wie, tylko zgaduje na podstawie Twoich
terminów. Takie zdania popraw albo usuń. Miejsce w nawiasie kwadratowym uzupełnij sama.

**Pytanie 5.** Najpierw dołącz plik z protokołem narady. Kliknij **+** obok pola
do pisania i wybierz **Upload files** (prześlij pliki):

![Dołączanie pliku](zrzuty/09-dolacz-plik.png)

Wybierz plik **protokol-narady.pdf**. Pojawi się nad polem do pisania. Wpisz pytanie
*Wypisz tylko moje zadania i terminy z tego protokołu.* i naciśnij Enter.

![Plik i pytanie](zrzuty/10-plik-i-pytanie.png)

![Pytanie 5](zrzuty/11-pytanie-5.png)

W protokole jest osiem zadań, a asystent wybrał tylko te, które są Twoje. Dodatkowo
znalazł termin projektu budżetu, który nie był w tabeli zadań, tylko w tekście protokołu.

## Krok 5. Ustaw przypomnienia w Kalendarzu

Weź listę terminów z pytania 3 i wpisz każdy termin do Kalendarza Google jako
wydarzenie, które powtarza się co miesiąc.

**1.** W Kalendarzu kliknij **Create** (utwórz), a potem **Event** (wydarzenie).
Wpisz tytuł, na przykład *Zapłacić fakturę za księgowość*.

**2.** Wybierz datę z właściwym dniem miesiąca, na przykład 10 lutego.

**3.** Kliknij **Does not repeat** (nie powtarza się). Uwaga: na liście **nie ma** opcji
„co miesiąc 10. dnia”. Jest tylko na przykład „co miesiąc w drugą środę”, a to
co miesiąc wypada innego dnia. Wybierz więc **Custom…** (niestandardowe).

![Lista powtarzania](zrzuty/12-kalendarz-powtarzanie.png)

**4.** Zmień **week** (tydzień) na **month** (miesiąc). Pod spodem pojawi się
**Monthly on day 10** (co miesiąc 10. dnia). Kliknij **Done** (gotowe), a potem
**Save** (zapisz).

![Co miesiąc 10. dnia](zrzuty/13-kalendarz-co-miesiac.png)

Od teraz Kalendarz będzie Ci przypominał co miesiąc. Kalendarz nie przesuwa terminów
z weekendu na piątek — jeśli 10. dzień miesiąca wypada w sobotę, przypomnienie też
przyjdzie w sobotę. Dlatego przy płatnościach warto ustawić przypomnienie dwa dni wcześniej.

## Gdy asystent odpowiada źle

- **Czegoś nie wie** — dopisz tę informację do odpowiedniego dokumentu i dodaj go
  do asystenta jeszcze raz.

- **Odpowiada nie tak, jak chcesz** — dopisz jedno zdanie do instrukcji, na przykład
  *Odpowiadaj w punktach*.

- Asystent **nie pamięta poprzednich rozmów**. Wszystko, co ma wiedzieć na stałe,
  musi być w dokumentach albo w instrukcji.

## Co dalej

- **Po tygodniu używania** zajrzyj do folderu **poziom-2-rozbudowa**. Nauczysz asystenta
  budżetu działu, sumowania faktur, przygotowywania grafik i czytania umów.
  Opis krok po kroku ze zrzutami: **poziom-2-rozbudowa/KROK-PO-KROKU**.

- **Jeśli zechcesz więcej**, w folderze **poziom-3-dla-chetnych** jest drugi asystent
  do zakupów wspólnych i sposób na przypomnienia, które przychodzą same.
  Opis krok po kroku: **poziom-3-dla-chetnych/KROK-PO-KROKU**.

- **Poziom 4** — Gemini czyta Twoją pocztę, kalendarz i dokumenty, dopisuje terminy
  z maili do Kalendarza i działa w panelu z boku Gmaila i Dokumentów. Do tego wybór
  modelu. Opis: **poziom-4-google-workspace/KROK-PO-KROKU**.

## Pliki do wiedzy asystenta

Część **Knowledge** (wiedza) to podręczna teczka asystenta. Co do niej włożysz, to asystent
wie w każdej rozmowie. Czego tam nie ma, tego nie wie — albo zgaduje.

### Co to jest plik „.md”

Większość dokumentów w tych folderach ma na końcu nazwy **.md**. To zwykły plik
tekstowy, taki jak z Notatnika, tylko z kilkoma umownymi znakami porządkującymi tekst:

- **#** na początku linii oznacza tytuł, **##** — śródtytuł,

- tekst między podwójnymi gwiazdkami, na przykład `**994**`, jest ważny (pogrubiony),

- pionowe kreski **|** oddzielają kolumny tabeli, a każdy wiersz pliku to wiersz tabeli,

- myślnik na początku linii to punkt na liście.

Dlaczego taki plik, a nie Word?

- **Asystent czyta go najdokładniej.** Tytuły i tabele mówią mu wprost, co jest czym:
  która kolumna to godzina, a która telefon. Z kolorowego Worda lub skanu PDF łatwiej
  coś źle odczytać.

- **Poprawisz go w minutę.** Otwierasz Notatnikiem, zmieniasz jedną linijkę, zapisujesz
  — bez formatowania i bez specjalnych programów.

- **Jest mały**, więc asystent ma miejsce na wszystkie dokumenty naraz.

Jeśli plik **.md** otwiera się w dziwnym programie albo wcale, kliknij go prawym
przyciskiem myszy i wybierz *Otwórz za pomocą* → *Notatnik*. Gemini przyjmuje też
dokumenty Google, pliki Word i PDF — dlatego umowy i zarządzenia możesz dodać w takiej
postaci, w jakiej je dostałaś.

### Poziom 1 — trzy pliki na start (folder poziom-1-start)

- **01-struktura.md** — kto jest kim w WiK: zarząd, kierownicy działów, komu kto podlega
  i do kogo iść w jakiej sprawie (na przykład laptop, urlop, faktura). Dzięki niemu
  asystent odpowie na pytanie „do kogo z tym?” i poprawnie zaadresuje maila.

- **02-godziny-pracy.md** — godziny pracy biur w każdy dzień tygodnia, numery telefonów
  wewnętrznych, dni wolne i święta w 2027 roku. Zawiera też zasadę, że zarządzenie
  Prezesa jest ważniejsze niż ten plik.

- **03-moje-terminy.md** — Twoje stałe obowiązki: co musisz zrobić danego dnia każdego
  miesiąca i raz w roku. Z niego asystent układa listę terminów na wybrany miesiąc.

### Poziom 2 — cztery pliki dokładane do tego samego asystenta (folder poziom-2-rozbudowa)

- **04-budzet-dzialu.md** — plan i wykonanie budżetu Działu 410 miesiąc po miesiącu
  oraz przepis, jak liczyć procent wykonania i prognozę na koniec roku. Asystent
  odczytuje z niego liczby; samo liczenie warto sprawdzić w arkuszu albo kalkulatorem.

- **05-motywy-grafik.md** — jak mają wyglądać grafiki działu: kolory, zasady
  (bez logo, najwyżej trzy linijki tekstu, zawsze numer 994 przy awarii) i gotowe opisy
  grafik na awarię, remont i inne okazje.

- **aneks-do-umowy.pdf** i **zarzadzenie.pdf** — przykład, że do wiedzy można dodać
  także zwykłe dokumenty PDF, które obowiązują dłużej.

### Poziom 3 — drugi asystent do zakupów wspólnych (folder poziom-3-dla-chetnych)

- **06-zasady-zakupow.md** — progi zakupów (kto decyduje i kiedy potrzebne są trzy
  oferty), zakaz dzielenia zamówień i kategorie kosztów do opisu faktur.

- **07-cennik.md** — ceny dostawców, rabaty za większą ilość i próg darmowej dostawy.

- **01-struktura.md** z poziomu 1 — żeby asystent znał osoby w dziale.

### Tych plików nie dodawaj do wiedzy

- **instrukcja-gema**, **dopisek-do-instrukcji** i **instrukcja-gema-zakupy** — ich tekst
  wklejasz w pole **Instructions** (instrukcje), a nie w **Knowledge**.

- **protokol-narady.pdf**, **faktury-listopad.md**, **faktura.pdf**
  i **zamowienia-zbiorowe.md** — to sprawy jednorazowe. Dołączasz je w rozmowie przyciskiem
  **+** obok pola do pisania. Zasada: co obowiązuje długo, idzie do wiedzy; co dotyczy
  jednej sprawy, dołączasz do rozmowy.

- **KROK-PO-KROKU**, **automatyczne-przypomnienia** i pliki z folderu **wzory-do-uzupelnienia**
  — to instrukcje dla Ciebie, nie dla asystenta. Wzory dodajesz dopiero po wpisaniu
  w nie swoich danych.

### Dobry plik do wiedzy

- **Jeden temat w jednym pliku** i nazwa, która mówi, co jest w środku.

- **Na górze data ostatniej poprawki** — asystent i Ty od razu wiecie, czy dane są aktualne.

- **Krótko i konkretnie**, jak dla nowej osoby w dziale. Jedna sprawa w jednym wierszu.

- **Po każdej zmianie** usuń stary plik z części **Knowledge**, dodaj nowy i kliknij
  **Update**. Asystent nie widzi zmian w pliku na Twoim komputerze.

- **Nie wpisuj** haseł, danych klientów ani informacji o sieci wodociągowej i systemach
  sterowania.

## Bezpieczeństwo danych

Rozmowy na koncie firmowym nie są używane do uczenia modeli Google — informuje o tym
napis pod polem do pisania. Mimo to nie wpisujemy do asystenta danych klientów ani
informacji o sieci wodociągowej i systemach sterowania.
