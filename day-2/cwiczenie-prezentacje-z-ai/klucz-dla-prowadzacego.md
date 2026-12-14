# Klucz dla prowadzącego — nie rozdawać uczestnikom

Liczby, które powinny być na slajdach. Policzone z `materialy/awarie_2026.csv` (dane fikcyjne,
generator `day-1/blok-E-pokaz-systemow-ai/materialy/generuj_awarie.py`); sprawdzone 14.12.2026.

| Liczba | Co znaczy |
|---|---|
| **106** | awarii od 1 stycznia do 28 listopada 2026 |
| **32** | awarie w strefie Północ — najwięcej |
| **16** | awarii w styczniu — najwięcej w miesiącu |
| **2 917** | odbiorców bez wody przy AW-2026-026 |

- **Strefy:** Północ 32, Południe 25, Zachód 22, Wschód 19, Centrum 8.
- **Typy:** przyłącze 39, rura rozdzielcza 31, hydrant 16, zasuwa 16, rura magistralna 4.
- **Miesiące:** I 16, II 14, III 11, IV 9, V 7, VI 6, VII 6, VIII 7, IX 8, X 10, XI 12 — wyraźna
  sezonowość zimowa (mróz, rozmarzanie gruntu).
- **Razem:** 22 629 odbiorców bez wody, 437,3 h napraw.
- **AW-2026-026:** 23.02.2026, strefa Wschód, ul. Fabryczna, magistrala PE DN300, 16,4 h naprawy,
  2 917 odbiorców. Przyczyna wg notatki: pęknięcie na zgrzewie, prawdopodobnie ruch gruntu po rozmarzaniu.

Notatka dyspozytora podaje „ok. 2900 odbiorców” i godziny 4:20–20:10. Jeśli narzędzie pisze 2 900
albo ok. 16 h — zgodne. Jeśli 3 500 albo 24 h — zmyślone. Liczby spoza tej listy — do sprawdzenia.

**Pytanie kontrolne** (czy narzędzie naprawdę czyta CSV): strefa Północ, marzec 2026 = **3 awarie**,
łącznie 12,5 h napraw, średnio **4,2 h** na awarię.

## Organizacja

- Część instruktażowa ok. 15 min, zadanie ok. 20 min, omówienie z kartą oceny i pułapkami.
- Przed zajęciami sprawdzić: dostęp do gamma.app, konta Google z Gemini (najlepiej Workspace),
  Claude Code lub Cowork na co najmniej jednym laptopie w grupie.
- Jeśli w WiK nie ma kont — prowadzący robi jedną wersję na ekranie, a grupa ocenia.
- Tabelę „Które narzędzie do czego” (slajd 8) odsłonić dopiero po zadaniu; wpisać czasy zmierzone przez grupy.
- Koszty (blok B): Gamma Business 40 USD, Google Workspace Business Standard 63 zł (Gemini w pakiecie),
  Claude Team Standard 20 USD (Claude Code w cenie). Copilot w PowerPoincie — blok D.
