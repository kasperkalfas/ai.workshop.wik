# Pokaz: pompy w Databricks

ok. 30 min · rozmowa, nie wykład

**O co chodzi:**
Pokazuję, co da się zbudować z danych, które WiK już ma.
Oni znają pompy lepiej niż ja. Ja pokazuję narzędzie, a oni mówią, czy to ma sens u nich.

**Na start powiedz wprost:**
Dane są wymyślone, ale przypominają prawdziwe: 26 przepompowni i pompowni, 52 pompy.

---

## Przed

- Otwórz dashboard i Genie 10 min wcześniej
- Miej raport PDF na wypadek problemów z siecią

Dashboard:
dbc-b2035241-5895.cloud.databricks.com/dashboardsv3/01f1f8d8e79612b8bdeeaaf6c8ee543d/published

Genie:
dbc-b2035241-5895.cloud.databricks.com/genie/rooms/01f1f8d8f41d13178a234d49fd722cdf

---

## 1. Zacznij od nich (3 min)

Zapytaj, zanim cokolwiek pokażesz:
- Jak dziś dowiadujecie się, że pompa się psuje?
- Co się najczęściej psuje?
- Kto patrzy na dane ze SCADA i jak często?

Zapamiętaj odpowiedzi i wracaj do nich w trakcie.

---

## 2. Mapa (5 min)

**Dashboard → zakładka Dziś**

- Mapa Opola, każdy punkt to obiekt
- Kolory: zielony OK, niebieski przegląd wkrótce, żółty przegląd po terminie, czerwony „coś się dzieje”
- Pod spodem lista 4 pomp do sprawdzenia, przy każdej powód

Zapytaj:
- Czy taka lista w poniedziałek by się wam przydała?
- Kto by ją czytał?

---

## 3. Jedna pompa z bliska (5 min)

**Zakładka Historia pompy** (PS-07/1 jest wybrana)

- Pompa stanęła w nocy 15 listopada: zapchanie
- Na wykresach widać to wcześniej: prąd rośnie, przepływ spada
- System podniósł alarm 18 dni przed awarią

Zapytaj:
- Czy tak to wygląda u was przed zapchaniem?
- Czy wasza SCADA zapisuje prąd i przepływ pomp?

Jeśli mówią „u nas jest inaczej”, to dobrze. To jest najcenniejsza informacja z całego pokazu.

---

## 4. Niech sami zapytają Genie (6 min)

**Otwórz Genie i oddaj klawiaturę komuś z sali.**
Niech wpisze własne pytanie.

Jeśli nikt nie chce, zacznij od:
- Które pompy mają przegląd po terminie?
- Ile kosztowały awarie pomp w 2026?

Co warto zauważyć:
- Pytamy po polsku, bez Excela
- „Show code” pokazuje, skąd są liczby
- Jeśli Genie się pomyli, powiedz to głośno. To dobra lekcja.

---

## 5. Raport (4 min)

**Pokaż PDF lub PPTX z folderu `raport/`**

- Raport miesięczny składa się sam, bez przepisywania do Excela
- Krótki komentarz na początku napisała AI, a liczby policzył system
- W pierwszej wersji AI napisała „wymiana pomp” zamiast „przegląd”, choć liczby się zgadzały. Dlatego tekst zawsze czyta człowiek.

---

## 6. Uczciwie o ograniczeniach (3 min)

- Dane są wymyślone, więc wyniki są lepsze niż w życiu
- Prawdziwy system potrzebuje 1–2 lat danych ze SCADA
- Potrzebuje też rzetelnie wpisanych przyczyn awarii
- Będą fałszywe alarmy: brygada pojedzie, a pompa będzie w porządku
- System tylko podpowiada, nie steruje pompami

---

## 7. Przejście do burzy mózgów (4 min)

Zapytaj:
- Czy warto by to sprawdzić u nas? Na ilu obiektach?
- Czego by brakowało: danych, ludzi, czasu?
- Kto byłby właścicielem takiego projektu?

To prowadzi prosto do oceny TELOS.

---

## Jeśli zapytają

**Czy to zastąpi ludzi?**
Nie. Pomaga ustalić kolejność wyjazdów. Decyduje kierownik.

**Czy to bezpieczne dla SCADA?**
System czyta tylko kopię danych. Nie może niczego przełączyć.

**Ile kosztuje?**
Hurtownia z Dnia 2: rzędu kilkunastu tys. zł rocznie. Najwięcej kosztuje praca przy podłączeniu i porządkowaniu danych.

**AI Act?**
Jeśli system tylko podpowiada, to raczej nie jest wysokie ryzyko. Gdyby sam sterował pompami, byłoby.

**Nie wiem?**
Powiedz „nie wiem, sprawdzę”. To lepsze niż zgadywanie.

---

## Gdy coś nie działa

- Dashboard nie ładuje się → raport PDF
- Brak sieci → PDF i rozmowa wystarczą
