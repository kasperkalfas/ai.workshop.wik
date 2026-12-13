# Zadanie 14: Szukanie pliku w gąszczu folderów

Ćwiczenie do szkolenia AI dla Wodociągów i Kanalizacji w Opolu (WiK Opole) — Claude Cowork i Claude Code, materiał dodatkowy do pracy własnej.

**Cel:** szukać po **treści**, nie po nazwie – opisać, czego szukacie,
i dostać ścieżkę do pliku.
**Poziom:** podstawowy
**Czas:** ok. 6 minut

## Materiały

- Folder `test-claude-code` (po zadaniu 13): `Wrzesien/`, `Pazdziernik/`,
  `archiwum/`. W archiwum leży `zal_3_korekta.xlsx` – nazwa nic nie mówi,
  ale w środku jest dział Transportu i Sprzętu.

## Kroki

1. Szukanie po treści:

   ```
   Znajdź w tym folderze i podfolderach wszystkie pliki, w których
   występuje dział „Transportu i Sprzętu". Podaj pełne ścieżki.
   ```

   **Sprawdź:** Claude wymienia **6 plików**, w tym
   `archiwum\zal_3_korekta.xlsx` – plik, którego po nazwie nikt by nie
   znalazł.

2. Pytanie mniej precyzyjne:

   ```
   W którym pliku jest najwyższa pojedyncza kwota w kolumnie
   Kwota wykonana? Podaj kwotę, dział i ścieżkę do pliku.
   ```

   **Sprawdź:** **860 000 zł, Dział Inwestycji**,
   `Pazdziernik\WiK_zestawienie_pazdziernik_PODSUMOWANIE.xlsx`.

3. Otwórzcie wskazany plik z podanej ścieżki i potwierdźcie kwotę
   w Excelu.

## Na co zwrócić uwagę

- Windows szuka po nazwie. Claude Code szuka **po treści i sensie** –
  zagląda do środka każdego pliku.
- **Zawsze proście o ścieżkę** – żeby sprawdzić samodzielnie, nie na
  słowo.
