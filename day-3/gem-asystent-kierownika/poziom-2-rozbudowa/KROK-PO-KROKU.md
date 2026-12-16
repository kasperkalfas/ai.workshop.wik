# Poziom 2 — rozbudowa asystenta krok po kroku

## Co to jest

Twój asystent z poziomu 1 zna już strukturę firmy, godziny pracy i Twoje terminy.
Teraz nauczysz go czterech nowych rzeczy:

- **budżetu działu** — ile wydaliśmy i czy zmieścimy się do końca roku,

- **sumowania faktur** — tabela z kwotami netto, VAT i brutto,

- **grafik** dla mieszkańców — na przykład o awarii,

- **czytania umów i zarządzeń** — co się zmienia i co trzeba poprawić u siebie.

Nie tworzysz nowego asystenta. Poprawiasz tego, którego już masz.

Czego asystent nadal nie zrobi:

- **nie policzy za Ciebie na pewno** — przy wielu kwotach potrafi się pomylić,
  dlatego prosimy go, żeby pokazywał, jak liczy. Sumę sprawdzasz na kalkulatorze,

- **nie opublikuje grafiki** — grafikę dla mieszkańców sprawdza Biuro Obsługi Klienta,

- **nie poprawi sam Twoich dokumentów** — powie, co zmienić, ale zmieniasz Ty.

> Zrzuty ekranu pochodzą z Gemini w wersji angielskiej. Przy każdym kroku podaję,
> jak nazywa się przycisk.

## Krok 1. Otwórz swojego asystenta do edycji

Wejdź na **gemini.google.com/gems/view**. W części **My Gems** znajdź swojego asystenta
i kliknij ikonę **ołówka** (Edit Gem — edytuj) po prawej stronie.

![Ikona ołówka przy asystencie](../zrzuty/14-p2-edytuj-gema.png)

## Krok 2. Dopisz cztery akapity do instrukcji

Otwórz plik **dopisek-do-instrukcji** z tego folderu i skopiuj tekst z szarej ramki.

W formularzu kliknij w pole **Instructions** (instrukcje), przejdź **na sam koniec**
tekstu, zrób jedną pustą linię i wklej dopisek. Niczego nie usuwaj — stara instrukcja
zostaje.

![Dopisek na końcu instrukcji](../zrzuty/15-p2-dopisek.png)

Po zmianie w prawym górnym rogu pojawi się napis **Gem not saved** (niezapisane)
i niebieski przycisk **Update**. Zapiszesz wszystko na końcu, w kroku 4.

## Krok 3. Dodaj cztery dokumenty

Przewiń formularz w dół do części **Knowledge** (wiedza). Kliknij znak **+** i dodaj
z tego folderu:

- **04-budzet-dzialu** — plan i wykonanie budżetu Działu 410,

- **05-motywy-grafik** — jak mają wyglądać nasze grafiki,

- **aneks-do-umowy** (PDF) — aneks z biurem rachunkowym,

- **zarzadzenie** (PDF) — zarządzenie Prezesa o pracy między świętami.

Powinno być teraz siedem kafelków: trzy stare i cztery nowe.

![Siedem dokumentów asystenta](../zrzuty/16-p2-dokumenty.png)

**Co dodać na stałe, a co tylko do rozmowy:**

- **umowy, aneksy, zarządzenia, budżet** — do asystenta na stałe, bo obowiązują długo,

- **faktury i protokoły** — tylko w rozmowie (spinaczem), bo to sprawy bieżące.

## Krok 4. Zapisz

Kliknij niebieski przycisk **Update** (aktualizuj) w prawym górnym rogu.
Gdy napis zmieni się na **Gem saved**, możesz wrócić strzałką w lewo.

## Krok 5. Wypróbuj — pięć zadań

Kliknij nazwę asystenta, żeby otworzyć z nim rozmowę. Zadaj po kolei pięć poleceń.
Przy każdym piszę, co powinno wyjść i na co uważać.

### Zadanie 1. Budżet

*Jak wygląda wykonanie budżetu po sierpniu? Zmieścimy się do końca roku?*

![Odpowiedź o budżecie](../zrzuty/17-p2-budzet.png)

Asystent pokazuje też, jak liczył — krok po kroku:

![Obliczenia budżetu](../zrzuty/18-p2-budzet-obliczenia.png)

**Sprawdź na kalkulatorze:** wydane od stycznia do sierpnia **12 435 000 zł**, to
**67,2 %** planu. Prognoza na koniec roku: 12 435 000 / 8 × 12 = **18 652 500 zł**,
czyli **152 500 zł ponad plan** (+0,8 %). W naszym teście wszystko się zgadzało.

### Zadanie 2. Faktury

Faktur nie dodajemy do asystenta na stałe. Dołączasz je do rozmowy:

**1.** Kliknij **+** z lewej strony pola do pisania i wybierz **Upload files**
(wgraj pliki).

**2.** Wybierz plik **faktury-listopad** z tego folderu.

**3.** Napisz: *Zsumuj te faktury.* i wyślij.

![Plik i polecenie w polu do pisania](../zrzuty/19-p2-faktury-plik.png)

Asystent robi tabelę: dostawca, netto, VAT, brutto i termin płatności. Sam zaznacza,
które terminy wypadają w weekend:

![Tabela faktur](../zrzuty/20-p2-faktury-tabela.png)

Pod tabelą podaje sumy i pokazuje, jak liczył:

![Sumy faktur](../zrzuty/21-p2-faktury-sumy.png)

**Sprawdź:** netto **21 888,70 zł**, VAT **4 335,40 zł**, brutto **26 224,10 zł**.
Dwie pułapki, na których asystenci często się mylą:

- szkolenie BHP jest **zwolnione z VAT** — brutto równa się netto,

- catering ma VAT **8 %**, nie 23 %.

Najpilniejsza jest faktura za catering — termin **2.12**.

### Zadanie 3. Aneks do umowy

*Co zmienia aneks do umowy? Co muszę poprawić w swoich terminach?*

Przy pytaniach o umowy Gemini wyświetla szarą ramkę, że nie jest prawnikiem.
To normalne. Dalej jest lista zmian:

![Co zmienia aneks](../zrzuty/22-p2-aneks.png)

A potem to, co trzeba poprawić w Twoim dokumencie z terminami:

![Co poprawić w terminach](../zrzuty/23-p2-aneks-terminy.png)

**Sprawdź:** od stycznia 2027 księgowość kosztuje **6 890 zł** zamiast 6 500 zł,
a fakturę płacisz **14.**, nie 10. dnia miesiąca — ale **dopiero od lutego**. Fakturę
za grudzień płacisz jeszcze po staremu. 14 lutego 2027 to niedziela, więc pierwsza
płatność po nowemu będzie w piątek **12.02**. Asystent wyłapał to sam.

Teraz otwórz swój plik **03-moje-terminy**, popraw wiersz o księgowości i dodaj plik
do asystenta jeszcze raz (stary kafelek usuń krzyżykiem).

### Zadanie 4. Zarządzenie Prezesa

*Jak pracujemy między świętami? Czy coś się zmienia w moich terminach?*

![Co zmienia zarządzenie](../zrzuty/24-p2-zarzadzenie.png)

**Sprawdź:** **31 grudnia jest dniem wolnym** (za 26 grudnia, który wypada w sobotę).
W pliku z godzinami pracy jest „31.12 do 12:00” — zarządzenie jest ważniejsze i asystent
to zauważył. Ostatni dzień roboczy grudnia to więc **środa 30.12**. Faktury do zapłaty
w tym roku oddajesz do księgowości do **28.12, godz. 12:00**.

### Zadanie 5. Grafika o awarii

*Zrób grafikę: awaria sieci na ulicy Kwiatowej, przerwa w dostawie wody do 18:00.*

![Grafika o awarii](../zrzuty/25-p2-grafika.png)

**Sprawdź:** granatowe tło, pomarańczowy pasek, najwyżej trzy linijki tekstu,
numer **994**, bez logo i bez ludzi. Przeczytaj każdą literę — polskie znaki
w grafikach bywają zniekształcone.

W naszym teście grafika była dobra, ale asystent **nie wypisał tekstu osobno**, chociaż
ma to w instrukcji. Asystent nie zawsze wykonuje wszystkie polecenia z instrukcji.
Wtedy po prostu dopisz w rozmowie:

*Wypisz mi osobno sam tekst z grafiki.*

Jeśli w grafice jest literówka: *Popraw tylko tekst, reszta bez zmian.*

Logo dodajesz sama po pobraniu grafiki (strzałka w dół na obrazku). Grafikę dla
mieszkańców przed publikacją sprawdza Biuro Obsługi Klienta.

## Gdy coś nie działa

- **Asystent nie widzi nowych dokumentów** — sprawdź, czy kliknęłaś **Update**.
  Potem zacznij **nową rozmowę** z asystentem — stara rozmowa może nie znać zmian.

- **Suma się nie zgadza** — napisz: *Policz jeszcze raz, pozycja po pozycji.*
  I zawsze sprawdź na kalkulatorze albo w arkuszu.

- **Asystent pomija część instrukcji** — przypomnij mu w rozmowie jednym zdaniem.
  Jeśli powtarza się to często, przenieś to zdanie na początek instrukcji.

## Co dalej

Jeśli zechcesz więcej, w folderze **poziom-3-dla-chetnych** jest drugi asystent —
do zakupów wspólnych — i sposób na przypomnienia, które przychodzą same.
Opis krok po kroku: **poziom-3-dla-chetnych/KROK-PO-KROKU**.
