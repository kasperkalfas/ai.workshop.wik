# Gemini — jak pisać dobre zapytania i ile Gemini „pamięta”

## W skrócie

- Dobre zapytanie ma cztery części: **P.K.Z.O.** — Persona, Kontekst, Zadanie,
  Ograniczenia.

- Podawaj **fakty**, a nie licz, że Gemini je zna. Dopisz *nie dodawaj faktów, których
  nie podałam*.

- Nie zaczynaj od nowa — **poprawiaj odpowiedź** kolejnymi krótkimi poleceniami.

- Gemini „pamięta” tylko ograniczoną ilość tekstu (**okno kontekstu**, liczone
  w **tokenach**). Przy długich rozmowach i dużych plikach zaczyna gubić szczegóły.

Przewodnik zakłada, że znasz już ekran Gemini (plik **PODSTAWY-GEMINI**).

## 1. Formuła P.K.Z.O.

Tę samą formułę poznaliście w Dniu 1 szkolenia. Działa w Gemini, Claude i Copilot.

| Litera | Co wpisać | Przykład z wodociągów |
|---|---|---|
| **P** — Persona | Kim ma być Gemini | *Jesteś rzecznikiem przedsiębiorstwa wodociągowego.* |
| **K** — Kontekst | Fakty: co, gdzie, kiedy, ile | *Dziś o 6:40 pękła rura na ul. Przykładowej, bez wody 300 osób, beczkowozy przy szkole nr 5, naprawa do 15:00.* |
| **Z** — Zadanie | Co dokładnie ma powstać i dla kogo | *Napisz mail do zarządu spółdzielni mieszkaniowej.* |
| **O** — Ograniczenia | Forma, długość, ton, czego nie robić | *Uprzejmie i rzeczowo, maks. 120 słów, temat w pierwszej linii, nie dopisuj faktów.* |

Kolejność nie jest ważna. Ważne, żeby były wszystkie cztery.

## 2. Słabe i dobre zapytanie — porównanie

**Słabe:** *Napisz maila o awarii.*

![Słabe zapytanie](../zrzuty/p0-38-slabe-zapytanie.png)

Gemini nic nie wie, więc wstawił puste miejsca: *[nazwa systemu]*, *[godzina]*,
*[szacowany czas]*. Taki mail trzeba napisać prawie od nowa.

**Dobre** — to samo, ale według P.K.Z.O.:

![Dobre zapytanie](../zrzuty/p0-39-dobre-zapytanie.png)

![Odpowiedź na dobre zapytanie](../zrzuty/p0-40-dobra-odpowiedz.png)

Mail ma temat, wszystkie fakty i prośbę do spółdzielni. Wystarczy przeczytać,
uzupełnić podpis i wysłać. Gemini pokazał go jako **Draft** (szkic) — przycisk
**Edit in Gmail** przenosi go do Gmaila, ale **nie wysyła**.

## 3. Poprawiaj, zamiast zaczynać od nowa

Kolejne polecenie w tej samej rozmowie korzysta z poprzedniej odpowiedzi. Ale pisz
jasno, czego chcesz. Polecenie *Teraz zrób z tego SMS do mieszkańców* Gemini
zrozumiał jako prośbę o **wysłanie** SMS-a i odmówił:

![Odmowa](../zrzuty/p0-41-odmowa.png)

Po doprecyzowaniu — *Nie wysyłaj niczego. Napisz tylko treść SMS-a…* — wszystko
zadziałało (150 znaków, mieści się w jednym SMS-ie):

![Treść SMS](../zrzuty/p0-42-poprawka-sms.png)

Wniosek: używaj słów **napisz treść**, **przygotuj szkic**, **zaproponuj** — wtedy
jest jasne, że Gemini ma tylko pisać.

## 4. Dwanaście zasad dobrego zapytania

1. **Podaj fakty.** Daty, godziny, liczby, nazwy. Czego nie podasz, Gemini zgadnie.

2. **Zabroń zmyślania.** *Nie dodawaj faktów, których nie podałam. Jeśli czegoś
   brakuje, wstaw [do uzupełnienia].*

3. **Powiedz, dla kogo.** Zarząd, mieszkańcy, pracownik, urząd — to zmienia ton
   i słownictwo.

4. **Określ formę i długość.** *W 5 punktach*, *tabela z kolumnami…*, *maks. pół
   strony*, *160 znaków*.

5. **Pokaż wzór.** Wklej poprzednie pismo i napisz *napisz w tym samym stylu*.

6. **Daj plik zamiast przepisywać.** Dołącz PDF lub Excel przyciskiem **+** i napisz,
   czego w nim szukać: *wypisz z protokołu tylko zadania Działu 410 z terminami*.

7. **Oddziel polecenie od tekstu.** Tekst do przerobienia wklej po słowach
   *Tekst:* albo w cudzysłowie — Gemini nie pomyli go z poleceniem.

8. **Jedno zadanie naraz.** Zamiast *streść, policz, napisz mail i zrób plakat* —
   cztery krótkie polecenia po kolei.

9. **Pozwól dopytać.** *Zanim zaczniesz, zadaj mi 3 pytania, jeśli czegoś
   brakuje.*

10. **Poproś o sprawdzenie.** *Na końcu wypisz, czego nie jesteś pewien.* Przy
    liczbach: *pokaż, jak to policzyłeś*.

11. **Źródła przy faktach z internetu.** Włącz **Search Google** albo dopisz
    *podaj źródła z linkami* — i kliknij przynajmniej jedno.

12. **Nowy temat — nowa rozmowa** (więcej w części 7 o tokenach).

## 5. Gotowe zapytania do skopiowania

Zamień tekst w nawiasach kwadratowych na swój.

**Mail**

> Jesteś asystentem kierownika działu w przedsiębiorstwie wodociągowym. Napisz mail
> do [kogo] w sprawie [czego]. Fakty: [daty, kwoty, ustalenia]. Ton [uprzejmy /
> stanowczy], maks. [100] słów, temat w pierwszej linii. Nie dodawaj faktów, których
> nie podałam.

**Streszczenie dokumentu** (dołącz plik)

> Streść załączony dokument dla członka zarządu, który ma 2 minuty. Najpierw
> 3 najważniejsze wnioski, potem lista decyzji do podjęcia z terminami. Jeśli czegoś
> w dokumencie nie ma, napisz „brak w dokumencie”.

**Tabela z pliku** (dołącz plik)

> Z załączonego pliku wypisz [faktury / zadania / terminy] w tabeli z kolumnami:
> [kolumny]. Nie licz sum — sumy policzę w arkuszu.

**Komunikat dla mieszkańców**

> Jesteś rzecznikiem wodociągów. Napisz komunikat o [płukaniu sieci / przerwie
> w dostawie] na [ulica, osiedle], [data, godziny]. Prostym językiem, dla osób
> starszych, maks. 8 zdań. Dodaj, co mieszkańcy mają zrobić przed i po.

**Przygotowanie do spotkania**

> Za godzinę mam spotkanie z [kim] w sprawie [czego]. Mój cel: [co chcę osiągnąć].
> Przygotuj: 3 argumenty, 3 trudne pytania, które mogę usłyszeć, i krótkie
> odpowiedzi na nie.

## 6. Zapytania o obrazy i filmy

**Obraz:** *co / kto* + *co robi* + *gdzie* + *światło i pora* + *styl* + *kadr* +
*bez napisów*.

> Pracownik wodociągów w niebieskim kombinezonie płucze hydrant na osiedlowej ulicy,
> jasne poranne światło, styl ilustracji, kadr pionowy, bez napisów.

**Film:** jak obraz, plus **ruch kamery** i **dźwięk**.

> Woda z kranu nalewa się do szklanki w jasnej kuchni, krople w zwolnionym tempie,
> kamera powoli przybliża się do szklanki, spokojna muzyka, bez napisów.

Poprawiaj jednym zdaniem: *zmień porę na zimową, reszta bez zmian*. Polskie
napisy dodaj potem sama w programie do grafiki — AI często psuje polskie litery.

## 7. Tokeny i okno kontekstu — ile Gemini „pamięta”

**Token** to kawałek tekstu, którym liczy AI — zwykle część słowa. Po polsku jedno
słowo to najczęściej **1–3 tokeny** (polskie słowa są długie i mają końcówki), po
angielsku średnio mniej. Dlatego ten sam tekst po polsku „zajmuje” więcej tokenów.

**Okno kontekstu** to ilość tekstu, którą Gemini widzi naraz w **jednej rozmowie**.
Wlicza się wszystko: Twoje pytania, jego odpowiedzi, dołączone pliki, instrukcja
i dokumenty Gema. Kolejne rozmowy mają osobne okna.

Ile to jest (stan: grudzień 2026, Google może to zmieniać). Wiersze Workspace są
z dokumentacji Google, wiersze kont prywatnych — z zestawień planów, które powołują
się na stronę pomocy Google:

| Konto | Okno kontekstu w aplikacji Gemini |
|---|---|
| Google Workspace Business Starter | 32 tys. tokenów |
| Google Workspace Business Standard, Enterprise Standard | 1 mln tokenów |
| Konto prywatne bez planu | 32 tys. tokenów |
| Google AI Plus | 128 tys. tokenów |
| Google AI Pro, AI Ultra | 1 mln tokenów |

Google podaje, że **1 mln tokenów to około 1 500 stron tekstu** (po angielsku;
po polsku mniej). **32 tys. tokenów to rząd kilkudziesięciu stron** — jeden dłuższy
regulamin albo kilka umów.

Jaki plan ma Twoje konto firmowe, powie administrator IT. W Gemini widać nazwę
planu pod nazwiskiem w menu po lewej (np. *Work • Pro*).

**Po czym poznać, że okno się zapełniło**

- Gemini „zapomina” ustalenia z początku rozmowy,

- myli fakty z różnych plików albo pomija końcówkę dużego dokumentu,

- odpowiedzi robią się ogólnikowe, a w długiej rozmowie coraz wolniejsze.

**Co wtedy zrobić**

- Poproś: *Streść naszą rozmowę w 10 punktach: ustalenia, liczby, otwarte sprawy.*
  Skopiuj streszczenie, zacznij **nową rozmowę** i wklej je na początku.

- Dołączaj **tylko potrzebne strony** albo rozdziały, a nie cały 200-stronicowy plik.

- Duży dokument dziel na części: *najpierw rozdziały 1–3*, potem *4–6*.

- To, co Gemini ma znać zawsze, wpisz do **Gema** (plik START-TUTAJ) — wtedy nie
  trzeba tego powtarzać w każdej rozmowie.

## 8. Limity użycia

Okno kontekstu to jedno. Osobno są **limity użycia** — ile pracy Gemini wykona dla
Ciebie w danym czasie:

Liczby poniżej pochodzą ze stron pomocy Google (stan: 15–16 grudnia 2026). Google
zmienia je kilka razy w roku — przed szkoleniem sprawdź je jeszcze raz.

**Konto firmowe (Google Workspace) — pytania do modeli**

Każdy model ma osobny limit. Liczy się każde wysłane pytanie. Liczby oznaczają
**pytania na 5 godzin**.

| Model | Business Starter | Business Standard | Business Plus | Enterprise Standard / Plus |
|---|---|---|---|---|
| **Everyday help** (4 Hydrogen) | dostęp podstawowy, bez stałej liczby | **100** | **100** | **200** |
| **Deeper analysis** (4 Neon) | dostęp podstawowy, bez stałej liczby | **30** | **30** | **50** |
| **Code and complex work** (4 Carbon) | brak | **10** | **10** | **20** |
| **Auto** | bez stałej liczby | bez stałej liczby | bez stałej liczby | bez stałej liczby |

„Dostęp podstawowy” na Business Starter oznacza, że Google nie podaje liczby
i zmienia limit w zależności od obciążenia.

**Co znaczy „100 pytań na 5 godzin”?**

- **Pytanie** to każda wiadomość, którą wysyłasz do Gemini. Krótkie „popraw drugi
  akapit” też się liczy, tak samo jak długie polecenie z plikiem.

- **5 godzin** liczy się od Twojego **pierwszego** pytania, a nie od północy.
  W tym czasie możesz wysłać do tego modelu najwyżej 100 wiadomości.

- Po 5 godzinach licznik **wraca do zera** i znowu masz 100.

Przykład: pierwsze pytanie wysyłasz o **8:00**. Do **13:00** masz 100 pytań do
Everyday help. Jeśli wykorzystasz je wszystkie do 11:00, Gemini przełączy Cię na
**Auto** i dalej będzie odpowiadał. Do Everyday help wrócisz o **13:00**. Następne
pytanie po 13:00 zaczyna kolejne okno 5 godzin.

Każdy model ma **osobny** licznik. Gdy skończy się limit Code and complex work
(10 pytań), nadal masz swoje 100 pytań do Everyday help.

Do Business Standard i Business Plus można dokupić dodatek **AI Expanded Access**
z wyższymi limitami — Google nie podaje dla niego liczb pytań.

**Konto firmowe — narzędzia**

| Narzędzie | Business Starter | Business Standard | Business Plus | Enterprise Standard / Plus |
|---|---|---|---|---|
| **Okno kontekstu** | 32 tys. tokenów | 1 mln | 1 mln | 1 mln |
| **Deep Research** | 1 raport na 4 h | 5 raportów na 4 h | 5 raportów na 4 h | 5 raportów na 4 h |
| **Obrazy** (tworzenie i edycja) | 20 dziennie | 100 dziennie | 100 dziennie | 100 dziennie |
| **Filmy** | 3 dziennie | 3 dziennie | 3 dziennie | 3 dziennie |
| **Muzyka** — utwory 30 s | 10 dziennie | 50 dziennie | 50 dziennie | 50 dziennie |
| **Muzyka** — pełne utwory (do 3 min) | 5 dziennie | 20 dziennie | 20 dziennie | 20 dziennie |
| **Audio Overviews** (podcast z dokumentu) | 20 dziennie | 20 dziennie | 20 dziennie | 20 dziennie |
| **Zadania zaplanowane** (Scheduled) | 10 aktywnych naraz | 10 aktywnych naraz | 10 aktywnych naraz | 10 aktywnych naraz |

Tabela pytań do modeli pochodzi z oficjalnej strony Google o limitach i jest pewna.
Tabela narzędzi pochodzi z porównań edycji Business i Enterprise, które są
w niektórych wierszach nieczytelne. Najmniej pewne są **filmy**, **zadania
zaplanowane** i kolumna **Business Plus** (przyjęto te same wartości co
w Business Standard) — potwierdź je u administratora.

**Kiedy limity się odnawiają**

- Pytania do modeli: **5 godzin** od pierwszego pytania w danym okresie (w pakietach
  z dostępem standardowym, np. Business Starter — **4 godziny**).

- Deep Research: **4 godziny**.

- Limity dzienne: o północy czasu kalifornijskiego, czyli **o 9:00 czasu polskiego**.

- Limity miesięczne: pierwszego dnia miesiąca, też o 9:00.

- Niewykorzystany limit **nie przechodzi** na kolejny okres i nie można go
  przekazać koleżance.

**Pliki dołączane do pytania** (wszystkie konta)

| Co | Limit |
|---|---|
| Liczba plików w jednym pytaniu | do 10 (plik z folderu liczy się osobno) |
| Plik wideo | do 2 GB |
| Inne pliki (PDF, Word, Excel, zdjęcia) | do 100 MB każdy |
| Łączna długość nagrań wideo | 5 minut (AI Pro, AI Ultra — 1 godzina) |
| Łączna długość nagrań audio | 10 minut (AI Pro, AI Ultra — 3 godziny) |
| Plik ZIP | do 10 plików i 100 MB, bez wideo i audio |

**Konta prywatne** (nie do pracy z danymi firmy)

Dla kont prywatnych Google nie podaje liczb pytań, tylko porównanie z kontem bez
planu:

| Plan | Limit użycia | Okno kontekstu |
|---|---|---|
| Bez planu (bezpłatny) | limit standardowy | 32 tys. tokenów |
| Google AI Plus | 2 razy więcej niż bez planu | 128 tys. tokenów |
| Google AI Pro | 4 razy więcej niż bez planu | 1 mln tokenów |
| Google AI Ultra | 5 lub 20 razy więcej niż AI Pro (zależnie od wariantu) | 1 mln tokenów |

Limit odnawia się co 5 godzin, aż do wyczerpania limitu tygodniowego. Po jego
przekroczeniu płatne plany mogą dalej pracować na słabszym modelu, a AI Pro i Ultra
mogą dokupić kredyty.

**W praktyce**

- 100 pytań na 5 godzin do Everyday help wystarczy na zwykły dzień pracy. Najszybciej
  kończy się **Code and complex work** (10 pytań) — używaj go tylko do trudnych zadań.

- Deep Research na Business Starter to **jeden raport na 4 godziny** — najpierw
  dopracuj pytanie, potem uruchom.

- Obrazy i filmy: nie generuj dziesięciu wersji „na próbę” — popraw jedną zdaniem.

## 9. Jaki masz pakiet i jaki wybrać dla WiK

### Jak sprawdzić swój pakiet

- W Gemini, w menu po lewej, pod nazwiskiem jest napis, np. **Work • Pro**. „Pro”
  oznacza edycję z tzw. dostępem Pro: Business Standard, Business Plus albo
  Enterprise. Limity sprawdź w odpowiedniej kolumnie tabel z rozdziału 8.

- Drugi sposób: kliknij wybór modelu. Jeśli na liście jest **Code and complex work**
  (4 Carbon), to **nie** jest Business Starter — Starter tego modelu nie ma.

- Dokładną nazwę pakietu zna administrator IT (konsola admin.google.com →
  **Płatności → Subskrypcje**). Business Standard i Plus mają w Gemini te same
  limity, Enterprise — 2 razy więcej pytań do modeli.

### Porównanie pakietów dla WiK

| Pakiet | Cena za osobę miesięcznie (umowa roczna) | Czy dla WiK |
|---|---|---|
| Business Starter | ok. 31,50 zł | **Nie.** Okno 32 tys. tokenów, brak Code and complex work, 1 raport Deep Research na 4 godziny. Asystent z kilkoma dokumentami i protokołem w PDF szybko dojdzie do limitu. |
| **Business Standard** | **ok. 63 zł** | **Tak — standard dla kadry kierowniczej.** Pełne limity z tabel wyżej, okno 1 mln tokenów, Gemy. |
| Business Plus | ok. 99 zł | Gdy w Google ma być poczta i dokumenty całej firmy. Gemini bez zmian, dopłata za bezpieczeństwo i archiwizację (Vault, zarządzanie urządzeniami) — ważne dla podmiotu kluczowego w rozumieniu przepisów o cyberbezpieczeństwie. |
| Enterprise | wycena indywidualna | Gdy licencji ma być więcej niż 300 — pakiety Business mają limit 300 użytkowników. Dwa razy więcej pytań do modeli (200 / 50 / 20 na 5 godzin), pozostałe limity jak w Business Standard. |

Przykład: **20 osób z kierownictwa na Business Standard** to ok. 63 zł × 20 × 12 =
**ok. 15 tys. zł rocznie**.

**Czego nie robić:** nie kupować pracownikom prywatnych planów Google AI Pro. Dane
firmy trafiłyby na prywatne konta, poza kontrolą WiK, a administrator nie ma nad
nimi żadnego nadzoru.

**Najpierw jedno pytanie: czy WiK pracuje w Microsoft 365?** Jeśli poczta
i dokumenty są w Microsofcie, Google Workspace byłby drugim systemem obok. Wtedy
rozsądniej:

- porównać Gemini z **Microsoft 365 Copilot** na tych samych zadaniach, albo

- kupić Business Standard tylko dla **grupy pilotażowej** (np. 10–20 osób na
  3 miesiące) i po pilotażu ocenić projekt według TELOS (Dzień 3).

> Ceny z cennika Google Workspace (stan: grudzień 2026). W wynikach nie było jasne,
> czy to kwoty netto, czy brutto — przed decyzją sprawdź aktualny cennik
> (workspace.google.com/intl/pl/pricing) albo ofertę partnera Google.

## 10. Ściąga na jedną kartkę

- **P.K.Z.O.**: kim jesteś, jakie fakty, co zrobić, w jakiej formie.

- **Fakty podawaj sama.** *Nie dodawaj faktów, których nie podałam.*

- **„Napisz treść”**, a nie „wyślij”.

- **Poprawiaj krótko** w tej samej rozmowie.

- **Nowy temat — nowa rozmowa.** Długa rozmowa = zapełnione okno kontekstu.

- **Duże pliki — tylko potrzebne fragmenty.**

- **Sprawdzaj** liczby, daty i nazwiska, zanim coś wyślesz.

- **Nie wpisuj** danych klientów ani informacji o sieci i systemach sterowania.

## Źródła

- Google Workspace Help — *Compare Business editions* i *Compare Enterprise editions*
  (wielkość okna kontekstu), knowledge.workspace.google.com.

- Gemini Apps Help — *Use Gemini Apps with a work or school Google Account*
  (1 mln tokenów ≈ 1 500 stron), support.google.com/gemini/answer/14620100.

- Google Workspace Help — *About AI usage limits* (limity pytań, odnawianie;
  aktualizacja 15.12.2026), knowledge.workspace.google.com.

- Gemini Apps Help — *Gemini Apps limits & upgrades* (konta prywatne),
  support.google.com/gemini/answer/16275805.

- Gemini Apps Help — limity plików, support.google.com/gemini/answer/14903178.

- Cennik Google Workspace, workspace.google.com/intl/pl/pricing; Google Workspace
  Help — *Wersje Business* (limit 300 użytkowników).
