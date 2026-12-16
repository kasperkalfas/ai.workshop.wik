"""Zadanie 2, krok 2: mapa kont „było → ma być” dla przeniesienia kosztów abonamentu do cen za 1 m3.

Źródła (tylko odczyt): Taryfy 24.11.2026.xlsx (III Abon 1-3, Założenia w. 17), Koszty VIII 2023 - VII2026/Koszty.xlsx.
Uruchomienie: uv run --with openpyxl python Wyniki/zadanie2/krok2_mapa_kont.py
"""
from __future__ import annotations

import re
from collections import defaultdict
from pathlib import Path

import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[2]
MODEL = ROOT / "Taryfy 24.11.2026.xlsx"
KOSZTY = ROOT / "Koszty VIII 2023 - VII2026" / "Koszty.xlsx"
OUT = Path(__file__).resolve().parent / "Zad2_krok2_mapa_kont.xlsx"
LATA_T = ["Rok 1", "Rok 2", "Rok 3"]

# ---------------------------------------------------------------- klucze z modelu
wbm = openpyxl.load_workbook(MODEL, data_only=True)


def mv(sh, ref):
    x = wbm[sh][ref].value
    return float(x) if isinstance(x, (int, float)) else 0.0


klucze = []
for sh in ["III Abon 1", "III Abon 2", "III Abon 3"]:
    g = {r: {c: mv(sh, f"{c}{r}") for c in ("HG", "HH", "HI", "HJ")} for r in range(13, 20)}
    k_od = g[14]["HH"] / g[14]["HG"]
    k_poczta = g[16]["HH"] / g[16]["HG"]
    k_1718 = (g[17]["HH"] + g[18]["HH"]) / (g[17]["HG"] + g[18]["HG"])
    klucze.append({
        "odczyt_luka": k_od,
        "odczyt_woda": g[14]["HI"] / g[14]["HH"],
        "rozl_poczta_luka": k_poczta,
        "rozl_inne_luka": 0.1 * k_poczta + 0.9 * k_1718,
        "rozl_luka": g[15]["HH"] / g[15]["HG"],
        "rozl_woda": g[15]["HI"] / g[15]["HH"],
        "razem_woda": g[13]["HI"] / g[13]["HH"],
        "luka": g[13]["HH"],
    })
wodomierze_model = [mv("Założenia", f"{c}17") for c in "FGH"]

# ---------------------------------------------------------------- księgi VIII 2025 - VII 2026
wbk = openpyxl.load_workbook(KOSZTY, read_only=True, data_only=True)
B = defaultdict(float)
for sh in ("08-12.2025", "01-07.2026"):
    for r in wbk[sh].iter_rows(min_row=2, values_only=True):
        k = str(r[0] or "")
        kw = float(r[5] or 0) - float(r[6] or 0)
        m = re.match(r"^503-(4\d)-(\d\d)-(\d{5})", k)
        if m:
            dz, ob, seg = m.groups()
            if seg == "00000":
                continue
            if dz == "41":
                key = "41_53153" if seg == "53153" else ("41_01" if ob == "01" else "41_inne")
            elif dz == "42":
                key = "42_poczta" if seg == "42901" else "42_inne"
            else:
                key = dz
            B[key] += kw
        elif k.startswith("551-71-72143"):
            B["72143"] -= kw
        elif k.startswith("551-71-72243"):
            B["72243"] -= kw
        elif re.match(r"^501-11-\d\d-0-53153", k):
            B["531-53_SW"] += kw
        elif k.startswith("551-71-50344"):
            B["551_BOK"] += kw
        elif k.startswith("504-23-01-50345"):
            B["504_desz"] += kw

# ---------------------------------------------------------------- styl
wb = openpyxl.Workbook()
HFONT = Font(bold=True, color="FFFFFF")
HFILL = PatternFill("solid", fgColor="1F4E78")
SUB = PatternFill("solid", fgColor="DDEBF7")
TOT = PatternFill("solid", fgColor="FFF2CC")
NEW = PatternFill("solid", fgColor="E2EFDA")
CHG = PatternFill("solid", fgColor="FCE4D6")
thin = Side(style="thin", color="BFBFBF")
BOX = Border(top=thin, bottom=thin, left=thin, right=thin)
NUM = '#,##0;[Red]-#,##0;"–"'
PCT = '0.0%;[Red]-0.0%;"–"'
WRAP = Alignment(wrap_text=True, vertical="top")


def header(ws, row, labels, widths):
    for j, lab in enumerate(labels, 1):
        c = ws.cell(row, j, lab)
        c.font, c.fill, c.border = HFONT, HFILL, BOX
        c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
    for j, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(j)].width = w


def put(ws, row, vals, fmt=None, fill=None, bold=False):
    for j, x in enumerate(vals, 1):
        c = ws.cell(row, j, x)
        c.border = BOX
        c.alignment = WRAP
        if isinstance(x, (int, float)) or (isinstance(x, str) and x.startswith("=")):
            c.number_format = fmt[j - 1] if isinstance(fmt, list) else (fmt or NUM)
        if fill:
            c.fill = fill
        if bold:
            c.font = Font(bold=True)


k1 = klucze[0]

# ---------------------------------------------------------------- Opis
ws = wb.active
ws.title = "Opis"
ws.column_dimensions["A"].width = 125
txt = [
    ("Zadanie 2, krok 2: mapa kont „było → ma być” (przeniesienie kosztów abonamentu do cen za 1 m³)", True),
    ("", False),
    ("Zasada docelowa", True),
    ("1. Księgowanie źródłowe kosztów działu sprzedaży zostaje bez zmian (503-41 odczyty, 503-42 rozliczenia, 503-43 pozostałe). Zachowujemy pełny koszt odczytu i rozliczenia; "
     "jest potrzebny do kolejnego wniosku taryfowego (III Abon) i do kontroli przychodów z abonamentu.", False),
    ("2. Zmienia się tylko etap rozliczenia kosztu własnego. Koszt SP dzielimy na dwie części:", False),
    ("   a) część pokrytą abonamentem: zostaje na koszcie własnym abonamentu woda / kanalizacja (segmenty 72143 / 72243, jak dziś);", False),
    ("   b) część przeniesioną do ceny za 1 m³: nowe analityki kosztu własnego „abonament przeniesiony do ceny wody” i „… do ceny ścieków” "
     "(propozycja numerów: 72144 i 72244, do potwierdzenia wolnych numerów w planie kont). W raportach dla taryfy sumują się z kosztem własnym SW (72111) i SK (72221).", False),
    ("3. Podział robimy co miesiąc stałym kluczem z taryfy (arkusz Klucze). Raz w roku dodajemy kontrolę wynikową: koszt rzeczywisty minus przychód z abonamentu "
     "(arkusz Wzór_księgowań, punkt 4).", False),
    ("4. Narzut kosztów ogólnych na abonament (551-71-72143 / 72243): model w latach taryfowych nie obciąża nim abonamentu (II SP R w. 141 = 0). Zalecenie: zostawić te konta, "
     "żeby była widoczna pełna kwota narzutu, i przeksięgować 100% na nowe analityki 72144 / 72244.", False),
    ("5. Bez zmian: BOK (503-44 → 551-71-50344, koszt ogólny) i deszczówka (503-45 → 504-23-01-50345). Oba układy zgadzają się z modelem.", False),
    ("6. Do zmiany: klucz rozliczenia Działu Wodomierzy (531-53). Model zakłada przeniesienie wodomierzy i robocizny OiM z sieci wodociągowej (SW) do odczytów (SP) "
     f"w kwocie {wodomierze_model[0]:,.0f} zł w roku 1; w 2025/26 księgi przypisały do 503-41 tylko {B['41_53153']:,.0f} zł.".replace(",", " "), False),
    ("", False),
    ("Legenda kolorów w arkuszu Mapa_kont: zielony = nowe konto lub analityka, pomarańczowy = zmiana klucza lub sposobu rozliczenia, bez koloru = bez zmian.", False),
    ("", False),
    ("Do potwierdzenia z klientem", True),
    ("• Na jakie konto przeciwstawne trafiają dziś rozliczenia 503-41/42/43-…-00000 (Ma)? W zestawieniu Koszty.xlsx tego konta nie ma; zakładamy, że to koszt własny abonamentu woda/kanalizacja.", False),
    ("• Czy numery 72144 / 72244 są wolne i czy system pozwala na automatyczne przeksięgowanie procentowe (klucz) na koniec miesiąca?", False),
    ("• Klucz woda/ścieki: model stosuje proporcję przychodów abonamentowych (odczyt ok. 49/51, rozliczenie ok. 42/58). Założenia w. 17 podają 48/52. Rekomendujemy klucze z modelu (arkusz Klucze), "
     "bo dają zgodność z ceną zatwierdzoną w taryfie.", False),
    ("• Odczyty w gminach Izbicko, Komprachcice, Prószków, Tarnów Op. (503-41-21/31/41/51): model przenosi lukę także z tych obszarów do cen Aglomeracji Opole. "
     "Trzeba zdecydować, czy księgi mają to odwzorować, czy model trzeba skorygować.", False),
]
for r, (t, b) in enumerate(txt, 1):
    c = ws.cell(r, 1, t)
    c.alignment = WRAP
    if b:
        c.font = Font(bold=True, size=12 if r == 1 else 11)

# ---------------------------------------------------------------- Klucze
ws = wb.create_sheet("Klucze")
header(ws, 1, ["Klucz", "Zastosowanie (konta)", "Rok 1", "Rok 2", "Rok 3", "Źródło w modelu"], [44, 46, 11, 11, 11, 60])
rows = [
    ("Odczyt: udział przeniesiony do ceny za m³", "503-41 (wszystkie rodzaje i obszary)", "odczyt_luka", "III Abon n: HH14 / HG14"),
    ("Odczyt: w tym woda (reszta = ścieki)", "podział części przeniesionej z 503-41", "odczyt_woda", "III Abon n: HI14 / HH14"),
    ("Rozliczenie: usługi pocztowe, udział przeniesiony", "503-42-…-42901 usługi pocztowe", "rozl_poczta_luka", "III Abon n: HH16 / HG16 (korespondencja)"),
    ("Rozliczenie: pozostałe rodzaje, udział przeniesiony", "503-42 (bez 42901) i 503-43", "rozl_inne_luka", "10% × HH16/HG16 + 90% × (HH17+HH18)/(HG17+HG18)"),
    ("Rozliczenie: średni udział przeniesiony (kontrolnie)", "503-42 + 503-43 razem", "rozl_luka", "III Abon n: HH15 / HG15"),
    ("Rozliczenie: w tym woda (reszta = ścieki)", "podział części przeniesionej z 503-42/43", "rozl_woda", "III Abon n: HI15 / HH15"),
    ("Narzut ogólny 551-71-72143 / 72243: udział przeniesiony", "551-71-72143 → woda, 551-71-72243 → ścieki", None, "II SP R w. 141 = 0 w latach taryfowych"),
]
r = 2
for lab, zast, key, src in rows:
    vals = [klucze[i][key] for i in range(3)] if key else [1.0, 1.0, 1.0]
    put(ws, r, [lab, zast, *vals, src], fmt=[None, None, PCT, PCT, PCT, None])
    r += 1
r += 1
put(ws, r, ["Przeniesienie razem wg modelu [zł]", "Założenia w. 18", *[k["luka"] for k in klucze], "III Abon n: HH13"], fill=TOT, bold=True)
r += 1
put(ws, r, ["Wodomierze + robocizna OiM: SW → SP [zł]", "531-53 → 503-41 zamiast 501-11", *wodomierze_model, "Założenia w. 17"], fill=TOT, bold=True)
r += 2
ws.cell(r, 1, "Klucze dotyczą lat taryfy. Przy zmianie cen (rok 2, 3) klucz w systemie trzeba zaktualizować z dniem wejścia nowych cen.").font = Font(italic=True)

# ---------------------------------------------------------------- Mapa kont
ws = wb.create_sheet("Mapa_kont")
cols = ["Lp.", "Element kosztu", "Konto źródłowe (było i zostaje)", "Rozliczenie dziś (było)", "Rozliczenie docelowe: część w abonamencie",
        "Rozliczenie docelowe: część przeniesiona → woda", "Rozliczenie docelowe: część przeniesiona → ścieki", "Klucz (rok 1)",
        "Rodzaj zmiany", "Kwota 2025/26 w księgach [zł]", "Uzasadnienie / źródło w modelu"]
header(ws, 1, cols, [5, 30, 28, 30, 30, 30, 30, 22, 18, 15, 50])
od = f"{k1['odczyt_luka']:.1%} do m³; woda {k1['odczyt_woda']:.1%}"
mapa = [
    ("Odczyty – Opole (wszystkie rodzaje kosztów)", "503-41-01-RRRRR", "503-41-01-00000 → koszt własny abonamentu (72143/72243)*",
     f"72143 / 72243: {1-k1['odczyt_luka']:.1%}", "72144 (nowe): luka × klucz woda", "72244 (nowe): luka × (1 − klucz woda)", od,
     "Nowe analityki + klucz", B["41_01"], "III Abon: pula odczytu = II SP O-AO; luka HH14 → II SW-AO w. 145 i II SK-AO w. 150", NEW),
    ("Odczyty – Izbicko, Komprachcice, Prószków, Tarnów Op. (usługi ISPA)", "503-41-21/31/41/51-42914", "503-41-xx-00000 → j.w.",
     f"72143 / 72243: {1-k1['odczyt_luka']:.1%}", "72144: luka × klucz woda", "72244: luka × (1 − klucz woda)", od,
     "Nowe analityki + decyzja", B["41_inne"], "Model ujmuje ATO/AP w puli odczytu (II SP O-ATO, O-AP), ale lukę kieruje tylko do cen AO. Do decyzji (Opis).", CHG),
    ("Odczyty – rozliczenie Działu Wodomierzy", "503-41-01-53153", "j.w. (wchodzi do kosztu odczytu)",
     f"72143 / 72243: {1-k1['odczyt_luka']:.1%}", "72144", "72244", od, "Klucz jak odczyt", B["41_53153"],
     "Część wodomierzy w SP; ok. 64% wraca przez lukę do ceny za m³", None),
    ("Dział Wodomierzy – klucz podziału SW / SP", "531-53-RRRRR", "531-53-00000 → 501-11-01-0-53153 (SW) i 503-41-01-53153 (SP)",
     "nowy klucz: do 503-41 wodomierze + robocizna OiM wg Założeń w. 17", "—", "—", f"SP: {wodomierze_model[0]:,.0f} zł/rok".replace(",", " "),
     "Zmiana klucza", B["531-53_SW"], f"Założenia w. 17: przeniesienie SW → SP (ok. 48% woda / 52% ścieki). W 2025/26 do SW trafiło {B['531-53_SW']:,.0f} zł".replace(",", " "), CHG),
    ("Rozliczenia – usługi pocztowe (korespondencja)", "503-42-01-42901", "503-42-01-00000 → koszt własny abonamentu*",
     f"72143 / 72243: {1-k1['rozl_poczta_luka']:.1%}", "72144: luka × klucz woda", "72244: luka × (1 − klucz woda)",
     f"{k1['rozl_poczta_luka']:.1%} do m³; woda {k1['rozl_woda']:.1%}", "Nowe analityki + klucz", B["42_poczta"],
     "III Abon: pula korespondencji HG16 = poczta + 10% reszty SP R; przychód prawie pokrywa koszt", NEW),
    ("Rozliczenia – pozostałe rodzaje (wynagrodzenia, amortyzacja itd.)", "503-42-01-RRRRR (bez 42901)", "503-42-01-00000 → koszt własny abonamentu*",
     f"72143 / 72243: {1-k1['rozl_inne_luka']:.1%}", "72144", "72244", f"{k1['rozl_inne_luka']:.1%} do m³; woda {k1['rozl_woda']:.1%}",
     "Nowe analityki + klucz", B["42_inne"], "III Abon: pule e-BOK (HG17) i pozostałe (HG18)", NEW),
    ("Sprzedaż – pozostałe", "503-43-01-RRRRR", "503-43-01-00000 → koszt własny abonamentu*",
     f"72143 / 72243: {1-k1['rozl_inne_luka']:.1%}", "72144", "72244", f"{k1['rozl_inne_luka']:.1%} do m³; woda {k1['rozl_woda']:.1%}",
     "Nowe analityki + klucz", B["43"], "W modelu część II SP R (zgodność z księgami w kroku 1, arkusz 5)", NEW),
    ("Narzut ogólny – abonament woda", "551-71-72143", "551-71-00000 → koszt własny abonamentu woda",
     "0% (model: brak narzutu w latach taryfowych)", "72144: 100%", "—", "100% do m³ (woda)", "Przeksięgowanie 100%", B["72143"],
     "Alok. koszt. w. 32: „503 alokowane proporcjonalnie na wodę i ścieki”; II SP R w. 141 = 0", CHG),
    ("Narzut ogólny – abonament kanalizacja", "551-71-72243", "551-71-00000 → koszt własny abonamentu kanalizacja",
     "0%", "—", "72244: 100%", "100% do m³ (ścieki)", "Przeksięgowanie 100%", B["72243"], "j.w.", CHG),
    ("Biuro Obsługi Klienta", "503-44-01-RRRRR", "503-44-01-00000 → 551-71-50344 (koszt ogólny)", "bez zmian", "—", "—", "—", "Bez zmian", B["551_BOK"],
     "Model nie ujmuje BOK w abonamencie (krok 1, arkusz 5)", None),
    ("Sprzedaż – rozliczenie kanalizacji deszczowej", "503-45-01-RRRRR", "503-45-01-00000 → 504-23-01-50345", "bez zmian", "—", "—", "—", "Bez zmian", B["504_desz"],
     "Założenia w. 18: pracownicy „deszczowi” SP przypisani do deszczówki", None),
    ("Gotowość świadczenia usług", "brak osobnego konta", "—", "—", "—", "—", "≈ 0 zł", "Bez zmian", 0,
     "Model: stawka gotowości 0,001 zł; koszt wyłączony z SW/SK (w. 144/149) w kwocie ok. 500 zł/rok", None),
]
r = 2
for i, row in enumerate(mapa, 1):
    *vals, fill = row
    put(ws, r, [i, *vals], fill=fill)
    r += 1
r += 1
ws.cell(r, 2, "* Konto przeciwstawne rozliczeń 503-4x-00000 nie występuje w Koszty.xlsx; do potwierdzenia z działem księgowości.").font = Font(italic=True)
r += 1
ws.cell(r, 2, "RRRRR = segment rodzajowy (np. 43001 wynagrodzenia, 41102 materiały). Struktura segmentów bez zmian.").font = Font(italic=True)
ws.freeze_panes = "C2"

# ---------------------------------------------------------------- Symulacja 2025/26
ws = wb.create_sheet("Symulacja_2025_26")
header(ws, 1, ["Element", "Konto", "Koszt VIII 2025–VII 2026", "Klucz: do m³", "Klucz: woda", "Zostaje w abonamencie",
               "Przeniesione → woda (72144)", "Przeniesione → ścieki (72244)"], [44, 26, 16, 12, 12, 16, 16, 16])
sim = [
    ("Odczyty – Opole", "503-41-01", B["41_01"], k1["odczyt_luka"], k1["odczyt_woda"]),
    ("Odczyty – Dział Wodomierzy", "503-41-01-53153", B["41_53153"], k1["odczyt_luka"], k1["odczyt_woda"]),
    ("Odczyty – inne gminy (ISPA)", "503-41-21/31/41/51", B["41_inne"], k1["odczyt_luka"], k1["odczyt_woda"]),
    ("Rozliczenia – usługi pocztowe", "503-42-01-42901", B["42_poczta"], k1["rozl_poczta_luka"], k1["rozl_woda"]),
    ("Rozliczenia – pozostałe rodzaje", "503-42-01", B["42_inne"], k1["rozl_inne_luka"], k1["rozl_woda"]),
    ("Sprzedaż – pozostałe", "503-43-01", B["43"], k1["rozl_inne_luka"], k1["rozl_woda"]),
    ("Narzut ogólny – abonament woda", "551-71-72143", B["72143"], 1.0, 1.0),
    ("Narzut ogólny – abonament kanalizacja", "551-71-72243", B["72243"], 1.0, 0.0),
]
r = 2
for lab, konto, kw, kl, kwd in sim:
    put(ws, r, [lab, konto, kw, kl, kwd, f"=C{r}*(1-D{r})", f"=C{r}*D{r}*E{r}", f"=C{r}*D{r}*(1-E{r})"],
        fmt=[None, None, NUM, PCT, PCT, NUM, NUM, NUM])
    r += 1
put(ws, r, ["RAZEM", "", f"=SUM(C2:C{r-1})", f"=IF(C{r}=0,0,(G{r}+H{r})/C{r})", "", f"=SUM(F2:F{r-1})", f"=SUM(G2:G{r-1})", f"=SUM(H2:H{r-1})"],
    fmt=[None, None, NUM, PCT, None, NUM, NUM, NUM], fill=TOT, bold=True)
r += 2
ws.cell(r, 1, "Symulacja: klucze roku 1 taryfy zastosowane do kosztów z ksiąg za ostatni rok bazowy, tak jakby nowa taryfa już obowiązywała. "
              f"Dla porównania model zakłada przeniesienie {k1['luka']:,.0f} zł w roku 1 (bez narzutu ogólnego, który w modelu wynosi 0).".replace(",", " ")).alignment = Alignment(wrap_text=False)
r += 1
ws.cell(r, 1, "Klucze odczytu stosujemy też do 503-41-01-53153 (Dział Wodomierzy): po zmianie klucza 531-53 ta kwota wzrośnie, a z nią część przeniesiona do ceny za m³.").alignment = Alignment(wrap_text=False)

# ---------------------------------------------------------------- Wzór księgowań
ws = wb.create_sheet("Wzór_księgowań")
header(ws, 1, ["Krok", "Kiedy", "Wn", "Ma", "Kwota", "Opis"], [6, 18, 42, 42, 40, 60])
wz = [
    (1, "bieżąco", "503-41/42/43-OO-RRRRR", "konta rozrachunkowe / magazyn / płace", "koszt źródłowy", "Bez zmian: pełny koszt działu sprzedaży według rodzajów."),
    (2, "koniec miesiąca", "Koszt własny abonamentu woda (72143) / kanalizacja (72243)*", "503-4x-OO-00000", "suma kosztów 503-41/42/43 w miesiącu",
     "Bez zmian: dotychczasowe rozliczenie działu sprzedaży na koszt własny abonamentu."),
    (3, "koniec miesiąca (NOWE)", "Koszt własny – abonament przeniesiony do ceny wody (72144) / do ceny ścieków (72244)", "Koszt własny abonamentu woda (72143) / kanalizacja (72243)",
     "koszt odczytu × klucz odczytu + koszt rozliczenia × klucz rozliczenia (arkusz Klucze)",
     "Przeksięgowanie części kosztu abonamentu sfinansowanej ceną za 1 m³. Na 72143/72243 zostaje część pokryta abonamentem."),
    (4, "koniec miesiąca (NOWE)", "72144 / 72244", "551-71-72143 / 551-71-72243 (narzut ogólny)", "100% narzutu", "Narzut ogólny na abonament przenoszony w całości do ceny za m³ (zgodnie z modelem)."),
    (5, "koniec roku (kontrola)", "—", "—", "luka rzeczywista = koszt 72143+72243 przed krokiem 3 − przychody z abonamentu",
     "Porównanie luki rzeczywistej z przeksięgowaną (krok 3) i z wnioskiem taryfowym (Założenia w. 18). Różnica to sygnał do korekty klucza; nie jest księgowana."),
    (6, "raportowanie", "—", "—", "72111 + 72144 = koszt własny wody; 72221 + 72244 = koszt własny ścieków",
     "Zestawienia dla taryfy (AK 1-12, II SW/SK) pokazują koszt SP przeniesiony do m³ w wierszach „Alokacja kosztów Dz. Sprzedaży – odczyt / rozliczenie”."),
]
r = 2
for row in wz:
    put(ws, r, list(row), fill=NEW if "NOWE" in row[1] else None)
    r += 1
r += 1
ws.cell(r, 1, "* Konto przeciwstawne według przyjętego założenia; do potwierdzenia z działem księgowości.").font = Font(italic=True)

wb.save(OUT)
print("Zapisano:", OUT)
for k, val in sorted(B.items()):
    print(f"  {k:12} {val:>14,.0f}")
print("Klucze rok 1:", {k: round(v, 4) for k, v in k1.items()})
