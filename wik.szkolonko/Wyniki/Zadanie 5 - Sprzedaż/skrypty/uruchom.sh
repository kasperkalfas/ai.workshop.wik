#!/bin/bash
# Odtworzenie zestawienia sprzedaży (zadanie 5). Uruchamiać z katalogu głównego projektu.
# Wymaga: pdftotext (poppler), uv, soffice (LibreOffice, do przeliczenia formuł).
# Krok model.json (wartości z arkusza 'I Wolumeny' modelu) jest opisany w excel.py; plik model.json zapisano obok skryptów.
set -e
W=$(mktemp -d); D="$(cd "$(dirname "$0")" && pwd)"
pdftotext -layout "Sprzedaż/Sprzedaż - wszystko razem w tym 3 wsie z Prószkowa.pdf" "$W/a.txt"
pdftotext -layout "Sprzedaż/Sprzedaż - tylko 3 wsie z Prószkowa.pdf" "$W/b.txt"
python3 "$D/parse.py" "$W/a.txt" "$W/a.json"; python3 "$D/parse.py" "$W/b.txt" "$W/b.json"
python3 "$D/validate.py" "$W/a.json" | tail -1; python3 "$D/validate.py" "$W/b.json" | tail -1
(cd "$W" && python3 "$D/build.py")
cp "$D/model.json" "$W/"
uv run -q --with openpyxl python "$D/excel.py" "$W" "$W/Zestawienie_sprzedazy_taryfy_XII2023-X2026.xlsx"
soffice --headless --calc --convert-to xlsx --outdir "$D/.." "$W/Zestawienie_sprzedazy_taryfy_XII2023-X2026.xlsx"
