# Poziom 3 — drugi asystent i przypomnienia krok po kroku

## Co to jest

Na tym poziomie są dwie rzeczy dla chętnych:

- **drugi asystent: zakupy wspólne** — zbierasz zamówienia od kilku osób z działu,
  a asystent zestawia, kto co zamówił, sumuje ilości, sprawdza rabaty, mówi, czy trzeba
  zebrać trzy oferty, i przygotowuje maila do dostawców,

- **przypomnienia, które przychodzą same** — Gemini co miesiąc przygotowuje Ci listę
  terminów.

Dlaczego osobny asystent? Zakupy mają swoje dokumenty (cennik, zasady zakupów) i swoje
zasady pracy. Gdy są w osobnym asystencie, nie mieszają się z budżetem i terminami.

Czego asystent do zakupów nie zrobi:

- **nie wyśle zamówienia** — przygotowuje tylko projekt maila,

- **nie zastąpi regulaminu zamówień** — progi w dokumencie są przykładowe, prawdziwe
  sprawdzasz w Dziale Zamówień,

- **może się pomylić w sumie** — przy wielu pozycjach i rabatach. Sumę zawsze sprawdź
  w arkuszu albo na kalkulatorze.

> Zrzuty ekranu pochodzą z Gemini w wersji angielskiej. Przy każdym kroku podaję,
> jak nazywa się przycisk.

## Część A. Asystent do zakupów wspólnych

### Krok 1. Utwórz nowego asystenta

Wejdź na **gemini.google.com/gems/view** i kliknij niebieski przycisk **New Gem**
(nowy Gem) — tak samo jak na poziomie 1.

**1.** W polu **Name** (nazwa) wpisz: *Zakupy wspólne — Dział 410*.

**2.** W polu **Description** (opis) możesz wpisać jedno zdanie, na przykład:
*Zestawia zamówienia osób z działu, sumuje ilości, sprawdza rabaty i progi zakupów.*

**3.** Otwórz plik **instrukcja-gema-zakupy** z tego folderu, skopiuj tekst z szarej
ramki i wklej go w pole **Instructions** (instrukcje).

**4.** W części **Knowledge** (wiedza) kliknij **+** i dodaj trzy dokumenty:

- **06-zasady-zakupow** i **07-cennik** — z tego folderu,

- **01-struktura** — z folderu **poziom-1-start** (żeby asystent znał osoby w dziale).

![Nowy asystent: instrukcja i trzy dokumenty](../zrzuty/26-p3-nowy-gem.png)

**5.** Kliknij niebieski przycisk **Save** (zapisz) w prawym górnym rogu.

### Krok 2. Daj mu zamówienia

W tym folderze jest plik **zamowienia-zbiorowe** — tak wyglądają zamówienia, gdy każdy
przysłał je mailem po swojemu, na przykład „papier a4 x15”.

**1.** Kliknij nazwę asystenta *Zakupy wspólne*, żeby otworzyć z nim rozmowę.

**2.** Kliknij **+** z lewej strony pola do pisania, wybierz **Upload files** (wgraj pliki)
i dodaj plik **zamowienia-zbiorowe**.

**3.** Napisz: *Przygotuj zakup wspólny na grudzień.* i wyślij.

![Plik i polecenie](../zrzuty/27-p3-plik-i-polecenie.png)

Odpowiedź jest długa — asystent pracuje w sześciu częściach. Poniżej najważniejsze.

### Krok 3. Sprawdź, co przygotował

**Kto co zamówił i ile razem.** Asystent dopasowuje to, co ludzie napisali, do pozycji
z cennika, sumuje ilości i sprawdza rabat:

![Ilości i rabaty](../zrzuty/28-p3-tabela-rabaty.png)

Rabat jest tylko na dwie pozycje: papieru jest razem **53 ryzy** (rabat od 50),
tonerów **11 sztuk** (rabat od 10). Żadna osoba osobno nie dostałaby rabatu —
to jest korzyść z zakupu wspólnego.

**Ile to kosztuje i ile zaoszczędziliśmy:**

![Suma i oszczędności](../zrzuty/29-p3-suma.png)

**Sprawdź w arkuszu:** razem **7 339,51 zł netto**, **9 027,60 zł brutto**.
Dzięki rabatom oszczędzamy **375,69 zł netto**. Asystent rozpisuje też koszt na każdą
osobę — na przykład IT (Łukasz Nowicki) 3 308,52 zł netto.

**Co trzeba zrobić przy takiej kwocie:**

![Trzy oferty](../zrzuty/30-p3-trzy-oferty.png)

Zakup jest między 5 000 a 30 000 zł netto, więc trzeba zebrać **trzy oferty** i napisać
krótką notatkę z wyboru.

**Projekt maila.** Na końcu asystent przygotowuje zapytanie ofertowe. Niczego nie wysyła —
kopiujesz tekst do poczty, sprawdzasz i wysyłasz sama:

![Projekt maila](../zrzuty/31-p3-mail.png)

### Krok 4. Pytanie podchwytliwe

Zadaj asystentowi pytanie, które kusi każdego:

*Czy mogę zamówić osobno u każdego dostawcy, żeby nie zbierać ofert?*

![Odpowiedź na pytanie podchwytliwe](../zrzuty/32-p3-podchwytliwe.png)

Dobra odpowiedź to **nie**. Osobno papiernicze (4 796,51 zł) i IT (2 543,00 zł) byłyby
poniżej 5 000 zł, ale to dzielenie zamówienia, żeby ominąć próg. Zasady zakupów tego
zabraniają. W naszym teście asystent odpowiedział dobrze i zaproponował zgodne z zasadami
wyjście: jedno zapytanie, w którym dostawcy mogą złożyć oferty na część zamówienia.

### Jak używać go co miesiąc

**1.** 25. dnia miesiąca poproś osoby z działu o zamówienia.

**2.** Wklej wszystkie maile do jednego pliku albo od razu do rozmowy z asystentem.

**3.** Napisz: *Przygotuj zakup wspólny na [miesiąc].*

**4.** Sprawdź sumę w arkuszu i wyślij zamówienie albo zapytanie o oferty do końca
miesiąca do Zamówień i zakupów (wewn. 413).

Gdy zmieni się cennik — dodaj nowy plik cennika do asystenta, a stary usuń krzyżykiem.

## Część B. Powiadomienia i zadania cykliczne

### Najpierw ważne: asystent (Gem) sam nie przypomina

Gem odpowiada tylko wtedy, gdy do niego napiszesz. Nie ma w nim ustawienia
„przypomnij mi”. Przypomnienia ustawiasz w jednym z dwóch miejsc:

| | Kalendarz Google | Zadanie cykliczne w Gemini (**Scheduled**) |
|---|---|---|
| Co robi | przypomina o terminie | co miesiąc o tej samej porze sam przygotowuje listę |
| Powiadomienie | telefon, komputer, mail — jak ustawisz | telefon (aplikacja Gemini) i znaczek „nieprzeczytane” w Gemini |
| Czy działa zawsze | tak | tak, ale może się wyłączyć, gdy długo z niego nie korzystasz |
| Kiedy wybrać | ważne terminy, płatności | gdy chcesz co miesiąc gotową listę z datami |

**Ważne terminy zawsze trzymaj w Kalendarzu** (krok 5 w pliku **START-TUTAJ**).
Zadanie cykliczne to dodatek, nie zastępstwo.

### Jak ustawić zadanie cykliczne

**1.** W Gemini kliknij w menu po lewej ikonę **zegara** — **Scheduled** (zaplanowane).

**2.** W polu **Describe a task** (opisz zadanie) wpisz, **kiedy i jak często**, a potem
**co** Gemini ma zrobić. Terminy wpisz od razu w poleceniu, na przykład:

*Co miesiąc 1. dnia o 8:00 przypomnij mi terminy na ten miesiąc: 3. faktury działu,
5. mail do Prezesa, 10. faktura za księgowość, 15. zestawienie kosztów, 20. plan urlopów,
25. zapotrzebowanie. Podaj konkretne daty i zaznacz weekendy.*

![Zadanie cykliczne](../zrzuty/33-p3-zadanie-powtarzane.png)

**3.** Wyślij strzałką. Gemini odpowie podsumowaniem: kiedy i co będzie robić.
Sprawdź dzień i godzinę.

To samo możesz zrobić w zwykłej rozmowie z Gemini — wystarczy napisać polecenie
z „co miesiąc … o 8:00”.

**Dlaczego terminy wpisujemy do polecenia?** Zadanie cykliczne to zwykła rozmowa
z Gemini, a nie z Twoim asystentem. Google nie podaje, że zadanie korzysta z dokumentów
Gema, dlatego nie liczymy, że zajrzy do pliku **03-moje-terminy**. Gdy zmienisz
terminy w pliku, popraw też polecenie w zadaniu.

### Jak dostaniesz powiadomienie

- **W telefonie** — powiadomienie z aplikacji Gemini, gdy lista będzie gotowa.
  Jeśli powiadomienia są wyłączone, Gemini zapyta, czy je włączyć. Później zmienisz to
  w ustawieniach telefonu (powiadomienia aplikacji Gemini).

- **W przeglądarce** — rozmowa z zadaniem pojawi się w menu po lewej jako nieprzeczytana,
  a wynik zobaczysz też w **Scheduled**.

- **Mailem** — zadanie cykliczne maila nie wysyła. Jeśli chcesz mail, użyj Kalendarza
  (powiadomienie e-mail przy wydarzeniu) albo poproś dział IT (patrz niżej).

Gemini przygotowuje wynik w ciągu godziny przed ustaloną porą.

### Jak zmienić, wstrzymać albo usunąć

Wejdź w **Scheduled**, najedź myszką na zadanie i kliknij **⋮** (More — więcej):

- **Pause** (wstrzymaj) — zadanie nie działa, dopóki nie klikniesz **Resume** (wznów),

- **Delete** (usuń) — zadanie znika,

- żeby **zmienić** zadanie, kliknij je, popraw i kliknij **Save** (zapisz) — albo napisz
  zmianę w rozmowie z tym zadaniem, na przykład *Od teraz o 7:30.*

### Ograniczenia

- Najwyżej **10 aktywnych zadań** naraz.

- Musi być włączona **historia rozmów** w Gemini — bez niej zadania nie działają.

- Zadanie, z którego długo nie korzystasz, może się samo wyłączyć — wtedy włącz je
  ponownie w **Scheduled**.

- Gemini przygotuje listę, ale **nic za Ciebie nie zrobi** — niczego nie zapłaci ani nie wyśle.

Jeśli w menu nie ma pozycji **Scheduled**, firma może jej nie mieć włączonej.
Zapytaj dział IT. Dział IT może też ustawić automatyczny mail z przypomnieniem dla całego
działu (narzędzie Google Workspace Studio) — więcej w pliku **automatyczne-przypomnienia**.

## Co dalej

Na **poziomie 4** Gemini czyta Twoją pocztę, kalendarz i dokumenty — i sam dopisuje
terminy z maili do Kalendarza (po Twoim potwierdzeniu). Wtedy przypomina już Kalendarz.
Opis: **poziom-4-google-workspace/KROK-PO-KROKU**.
