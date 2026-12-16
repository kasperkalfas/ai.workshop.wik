"""Zadanie 2, krok 1: ilościowe ujęcie przeniesienia kosztów abonamentu (SP) do cen za 1 m3.

Źródła (tylko odczyt):
  - Taryfy 24.11.2026.xlsx: III Abon 1-3 (HD..HJ, w. 13-19), II SP O-AO/ATO/AP, II SP R,
    II SW-AO / II SK-AO (w. 145-146 / 150-151), Założenia (w. 17-18)
  - Koszty VIII 2023 - VII2026/Koszty.xlsx: konta 503-4x oraz 551-71-72143/72243

Uruchomienie (z katalogu projektu):
  uv run --with openpyxl python Wyniki/zadanie2/krok1_przeniesienie_abonamentu.py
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
OUT = Path(__file__).resolve().parent / "Zad2_krok1_przeniesienie_abonamentu.xlsx"

LATA_T = ["Rok 1 taryfy", "Rok 2 taryfy", "Rok 3 taryfy"]
COL_T = ["X", "AK", "AX"]  # sumy roczne w arkuszach II
ABON = ["III Abon 1", "III Abon 2", "III Abon 3"]
LATA_H = ["VIII 2023–VII 2024", "VIII 2024–VII 2025", "VIII 2025–VII 2026"]
COL_H = ["F", "G", "H"]
POLROCZA = [("08-12.2023", "01-07.2024"), ("08-12.2024", "01-07.2025"), ("08-12.2025", "01-07.2026")]

SP_ODCZYT = ["II SP O-AO", "II SP O-ATO", "II SP O-AP"]
SP_ROZL = "II SP R"
OBSZAR = {"II SP O-AO": "AO", "II SP O-ATO": "ATO", "II SP O-AP": "AP", "II SP R": "cała Spółka"}

# ------------------------------------------------------------------ model
wbv = openpyxl.load_workbook(MODEL, data_only=True, read_only=False)


def v(sh, ref):
    x = wbv[sh][ref].value
    return float(x) if isinstance(x, (int, float)) else 0.0


GRUPY_ROWS_LABEL = {
    "amortyzacja": "Amortyzacja",
    "wynagrodzenia": "Wynagrodzenia z narzutami",
    "materiały": "Materiały",
    "energia": "Energia",
    "usługi obce": "Usługi obce",
    "pozostałe koszty": "Pozostałe koszty",
    "rozliczenie kosztów wydziałowych": "Koszty wydziałowe i działów pomocniczych",
    "alokowane koszty ogólne": "Koszty ogólnozakładowe (551-71)",
}


def grupa_z_tekstu(t: str):
    t = t.lower()
    for k, lab in GRUPY_ROWS_LABEL.items():
        if k in t:
            return lab
    return None


def pozycje_sp(sh):
    """Pozycje szczegółowe arkusza SP: (wiersz, grupa, nazwa, {kol: wartość})."""
    ws = wbv[sh]
    out, grupa, sekcja_b = [], None, False
    last = 147 if sh == "II SP O-AO" else 146
    for r in range(12, last):
        d = ws[f"D{r}"].value
        c = str(ws[f"C{r}"].value or "").strip()
        if not d:
            continue
        txt = str(d)
        if c == "b)":
            sekcja_b = True
            continue
        if c in ("2", "3", "4", "5", "6"):
            break  # korekty kwalifikowalności - poza kosztami eksploatacji
        nazwa = txt.lstrip("- ").strip()
        g = grupa_z_tekstu(nazwa) if nazwa[:1].islower() else None
        vals = {k: v(sh, f"{k}{r}") for k in COL_T + COL_H}
        if g and not sekcja_b:
            grupa = g
            continue
        if sekcja_b:
            if g is None:
                continue
            out.append((r, g, nazwa[:1].upper() + nazwa[1:], vals))
            continue
        if any(abs(x) > 0.004 for x in vals.values()):
            out.append((r, grupa, nazwa, vals))
    # kontrola: suma pozycji = koszty eksploatacji (w. 10)
    for k in COL_T + COL_H:
        s = sum(p[3][k] for p in out)
        tot = v(sh, f"{k}10")
        assert abs(s - tot) < 1, (sh, k, s, tot)
    return out


POZ = {sh: pozycje_sp(sh) for sh in SP_ODCZYT + [SP_ROZL]}

# III Abon: pule, przychody, luka, kierunek
PULE = [
    (14, "Odczyt"),
    (16, "Rozliczenie – korespondencja"),
    (17, "Rozliczenie – utrzymanie e-BOK"),
    (18, "Rozliczenie – pozostałe koszty"),
    (19, "Gotowość świadczenia usług"),
]
abon = []  # per rok: dict
for i, sh in enumerate(ABON):
    d = {}
    for r, _ in PULE + [(13, "RAZEM"), (15, "Rozliczenie razem")]:
        d[r] = {k: v(sh, f"{k}{r}") for k in ["HD", "HE", "HF", "HG", "HH", "HI", "HJ"]}
    # HI/HJ liczone tylko w w. 14 i 15 (odczyt, rozliczenie razem)
    abon.append(d)

# kontrola z arkuszami SW/SK i Założenia
for i, col in enumerate(COL_T):
    sw = v("II SW-AO", f"{col}145") + v("II SW-AO", f"{col}146")
    sk = v("II SK-AO", f"{col}150") + v("II SK-AO", f"{col}151")
    assert abs(sw - abon[i][13]["HI"]) < 1 and abs(sk - abon[i][13]["HJ"]) < 1
    zal = v("Założenia", f"{'FGH'[i]}18")
    assert abs(zal - abon[i][13]["HH"]) < 1, (zal, abon[i][13]["HH"])
    # pula odczytu = SP O-AO + O-ATO + O-AP
    pula = sum(v(s, f"{col}{147 if s == 'II SP O-AO' else 146}") for s in SP_ODCZYT)
    assert abs(pula - abon[i][14]["HG"]) < 1
    assert abs(v(SP_ROZL, f"{col}146") - abon[i][15]["HG"]) < 1

zal_wodomierze = [v("Założenia", f"{c}17") for c in "FGH"]

# Rozbicie luki na pozycje kosztowe (proporcjonalnie, zgodnie z mechanizmem modelu)
#  - odczyt: luka HH14 rozkładana proporcjonalnie do struktury puli (SP O-AO+ATO+AP)
#  - rozliczenie: pula korespondencji = usługi pocztowe + 10% pozostałych kosztów SP R,
#    pule e-BOK + pozostałe = 90% pozostałych kosztów SP R (tak liczy III Abon HG16:HG18)
rozbicie = []  # (rok_i, pula, arkusz, obszar, grupa, pozycja, koszt, luka, woda, ścieki)
for i, col in enumerate(COL_T):
    a = abon[i]
    w_od = a[14]["HI"] / a[14]["HH"]
    w_rz = a[15]["HI"] / a[15]["HH"]
    sh_od = a[14]["HH"] / a[14]["HG"]
    for sh in SP_ODCZYT:
        for r, g, n, vals in POZ[sh]:
            k = vals[col]
            if abs(k) < 0.005:
                continue
            l = k * sh_od
            rozbicie.append((i, "Odczyt", sh, OBSZAR[sh], g, n, k, l, l * w_od, l * (1 - w_od)))
    g16 = a[16]["HH"] / a[16]["HG"]
    g1718 = (a[17]["HH"] + a[18]["HH"]) / (a[17]["HG"] + a[18]["HG"])
    for r, g, n, vals in POZ[SP_ROZL]:
        k = vals[col]
        if abs(k) < 0.005:
            continue
        if r == 70:  # usługi pocztowe - w całości w puli korespondencji
            l = k * g16
        else:
            l = k * (0.1 * g16 + 0.9 * g1718)
        rozbicie.append((i, "Rozliczenie", SP_ROZL, OBSZAR[SP_ROZL], g, n, k, l, l * w_rz, l * (1 - w_rz)))
    s = sum(x[7] for x in rozbicie if x[0] == i)
    assert abs(s - a[13]["HH"]) < 1, (i, s, a[13]["HH"])

# ------------------------------------------------------------------ księgi
wbk = openpyxl.load_workbook(KOSZTY, read_only=True, data_only=True)
DZIAL = {
    "41": "503-41 Odczyty",
    "42": "503-42 Rozliczenia",
    "43": "503-43 Pozostałe",
    "44": "503-44 BOK",
    "45": "503-45 Rozliczenie kan. deszczowej",
}
POOL_OF_DZIAL = {"41": "Odczyt", "42": "Rozliczenie", "43": "Rozliczenie", "44": "BOK (poza pulą abonamentu w modelu)", "45": "Deszczówka (poza abonamentem)"}
OBSZAR_KS = {"01": "Opole", "02": "Opole (ISPA)", "21": "Izbicko", "31": "Komprachcice", "41": "Prószków", "51": "Tarnów Op."}


def grupa_konta(seg: str):
    if seg.startswith("400"):
        return "Amortyzacja"
    if seg.startswith("4190"):
        return "Energia"
    if seg.startswith("411"):
        return "Materiały"
    if seg.startswith("42") or seg in ("64004", "64009"):
        return "Usługi obce"
    if seg[:3] in ("430", "433", "435") or seg in ("64006", "64008"):
        return "Wynagrodzenia z narzutami"
    if seg.startswith("53"):
        return "Koszty wydziałowe i działów pomocniczych"
    return "Pozostałe koszty"


ksiegi = []  # (rok_i, dział, obszar, grupa, konto, nazwa, kwota)
ogolne = defaultdict(float)  # (rok_i, konto) -> kwota
for i, (p1, p2) in enumerate(POLROCZA):
    for sh in (p1, p2):
        for row in wbk[sh].iter_rows(min_row=2, values_only=True):
            k = str(row[0] or "")
            wn, ma = float(row[5] or 0), float(row[6] or 0)
            if k.startswith(("551-71-72143", "551-71-72243")):
                ogolne[(i, k[:12])] += ma - wn
                continue
            m = re.match(r"^503-(4\d)-(\d\d)-(\d{5})", k)
            if not m:
                continue
            dz, ob, seg = m.groups()
            if seg == "00000":
                continue  # konta rozliczeniowe (przeniesienie na koszt własny)
            kw = wn - ma
            if abs(kw) < 0.005:
                continue
            nazwa = str(row[1] or "")
            nazwa = re.sub(r"^(Dział Sprzedaży - \S+( kanalizacji deszczowej)?|Biuro Obsługi Klienta|Dział Sprzedaży - rozliczenie kanalizacji deszczowej)\s*", "", nazwa)
            ksiegi.append((i, dz, ob, grupa_konta(seg), k[:17], nazwa, kw))

# ------------------------------------------------------------------ zapis
wb = openpyxl.Workbook()
H = Font(bold=True, color="FFFFFF")
HF = PatternFill("solid", fgColor="1F4E78")
SUBF = PatternFill("solid", fgColor="DDEBF7")
TOTF = PatternFill("solid", fgColor="FFF2CC")
B = Font(bold=True)
thin = Side(style="thin", color="BFBFBF")
BOX = Border(top=thin, bottom=thin, left=thin, right=thin)
NUM = '#,##0;[Red]-#,##0;"–"'
PCT = '0.0%;[Red]-0.0%;"–"'


def header(ws, row, labels, widths=None):
    for j, lab in enumerate(labels, 1):
        c = ws.cell(row, j, lab)
        c.font, c.fill, c.border = H, HF, BOX
        c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
    if widths:
        for j, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(j)].width = w


def put(ws, row, vals, fmt=None, fill=None, bold=False):
    for j, x in enumerate(vals, 1):
        c = ws.cell(row, j, x)
        c.border = BOX
        if isinstance(x, (int, float)) or (isinstance(x, str) and x.startswith("=")):
            c.number_format = fmt[j - 1] if isinstance(fmt, list) else (fmt or NUM)
        if fill:
            c.fill = fill
        if bold:
            c.font = B


# ---- Arkusz: Opis
ws = wb.active
ws.title = "Opis"
ws.column_dimensions["A"].width = 120
a1 = abon[0][13]
txt = [
    ("Zadanie 2, krok 1: ilościowe ujęcie przeniesienia kosztów abonamentu (Dział Sprzedaży, SP) do cen za 1 m³", True),
    ("", False),
    ("1. Jak model taryfowy liczy przeniesienie", True),
    ("• Koszty SP w arkuszach II SP O-AO/ATO/AP (odczyt) i II SP R (rozliczenie) pozostają w pełnej wysokości; model ich nie pomniejsza.", False),
    ("• III Abon 1–3, kol. HG: pule kosztów abonamentu: odczyt = II SP O-AO + O-ATO + O-AP; rozliczenie = II SP R, dzielone na korespondencję "
     "(usługi pocztowe + 10% reszty), e-BOK (stała 1 451 zł × 12 + 70 000 zł) i pozostałe (reszta).", False),
    ("• Kol. HF: przychody z abonamentu przy przyjętych stawkach (składnik × planowana liczba odczytów/rozliczeń). Stawki są celowo niższe od kosztów.", False),
    ("• Kol. HH = HG − HF: luka niepokryta abonamentem. Kol. HI/HJ: luka dzielona na wodę i ścieki proporcjonalnie do przychodów abonamentowych woda/ścieki (HD/HE).", False),
    ("• Luka trafia w całości do II SW-AO (w. 145–146) i II SK-AO (w. 150–151) jako „Alokacja kosztów Dz. Sprzedaży – odczyt / rozliczenie”, czyli do cen za 1 m³ taryfy Aglomeracji Opole. "
     "II SK-ATO i II SK-AP mają w tych wierszach 0.", False),
    ("• Założenia w. 18 („Zbyt wysokie koszty dla opłat abonamentowych”) to suma tych czterech wierszy; kontrola zgodności w skrypcie przeszła.", False),
    ("", False),
    ("2. Wynik (rok 1 taryfy)", True),
    (f"• Koszty SP ujęte w abonamencie: {a1['HG']:,.0f} zł; przychód z abonamentu wg stawek: {a1['HF']:,.0f} zł (pokrycie {a1['HF']/a1['HG']:.0%}).".replace(",", " "), False),
    (f"• Przeniesione do cen za 1 m³: {a1['HH']:,.0f} zł, w tym woda (SW) {a1['HI']:,.0f} zł, ścieki (SK) {a1['HJ']:,.0f} zł.".replace(",", " "), False),
    (f"• Odczyt: {abon[0][14]['HH']:,.0f} zł z {abon[0][14]['HG']:,.0f} zł ({abon[0][14]['HH']/abon[0][14]['HG']:.0%} puli); "
     f"rozliczenie: {abon[0][15]['HH']:,.0f} zł z {abon[0][15]['HG']:,.0f} zł ({abon[0][15]['HH']/abon[0][15]['HG']:.0%}).".replace(",", " "), False),
    ("", False),
    ("3. Najważniejsze ustalenia dla systemu księgowego", True),
    ("• Przeniesienie nie jest osobnym kosztem: to część kosztów 503-4x, która w taryfie jest finansowana ceną za m³. Księgi nadal będą pokazywać pełny koszt SP, "
     "a przychody z abonamentu pokryją go tylko w ok. połowie. Bez konta lub raportu rozliczeniowego abonament będzie wykazywał stałą stratę, a woda i ścieki zawyżoną marżę.", False),
    ("• Udział luki jest stały w obrębie puli: odczyt ok. 64% każdej pozycji kosztów odczytu, rozliczenie ok. 28%. Klucz wynika z modelu i można go przenieść do ksiąg jako współczynnik roczny.", False),
    ("• Klucz woda/ścieki w modelu to proporcja przychodów abonamentowych (odczyt ok. 49/51, rozliczenie ok. 42/58), a nie 48/52 z Założeń w. 17 (wodomierze). Trzeba wybrać jeden klucz.", False),
    ("• Koszty odczytu obszarów ATO i AP (ok. 77 tys. zł/rok) są w puli, ale ich część luki trafia do cen Aglomeracji Opole. To potencjalne subsydiowanie skrośne do wyjaśnienia.", False),
    ("• Wodomierze: w puli odczytu jest 691 tys. zł/rok „wdrożenie stacjonarnego odczytu” (II SP O-AO w. 46). Księgi pokazują, że wymiana wodomierzy jest już księgowana na 503-41 "
     "(materiały na remonty od 2024/25). Ok. 64% tych kosztów wraca przez lukę do SW/SK, więc przeniesienie SW→SP (Założenia w. 17) i przeniesienie SP→SW/SK (w. 18) częściowo się znoszą.", False),
    ("• Koszty ogólnozakładowe 551-71-72143/72243: w danych historycznych ok. 250–320 tys. zł/rok obciąża SP R; w latach taryfowych model przyjmuje 0 (II SP R w. 141). "
     "W księgach te pule nadal są naliczane (arkusz 4).", False),
    ("• 503-45 (rozliczenie kanalizacji deszczowej) jest poza abonamentem: zgodnie z Założeniami pracownicy „deszczowi” trafiają do deszczówki.", False),
    ("• Pula „rozliczenie” w modelu (II SP R) odpowiada kontom 503-42 i 503-43. Biuro Obsługi Klienta (503-44, ok. 130–230 tys. zł/rok wynagrodzeń) nie wchodzi do kalkulacji abonamentu "
     "(arkusz 5: różnica w wynagrodzeniach = wynagrodzenia BOK). Do ustalenia, gdzie model ujmuje koszty BOK i czy zalecenia mają je obejmować.", False),
    ("• Pula „odczyt” w modelu odpowiada kontom 503-41 (różnice do ksiąg poniżej 10 tys. zł/rok: koszty ATO/AP ujęte w modelu poza 503-41).", False),
    ("", False),
    ("4. Arkusze", True),
    ("1_Przeniesienie: pule, przychody, luka i kierunek, lata 1–3 taryfy (III Abon 1–3).", False),
    ("2_Rozbicie_pozycje: luka rozpisana na pozycje kosztowe SP, z podziałem woda/ścieki.", False),
    ("3_Rozbicie_rodzaje: zestawienie według grup rodzajowych i obszarów.", False),
    ("4_Księgi_SP: obroty kont 503-41…45 oraz 551-71-72143/72243, VIII 2023 – VII 2026, według rodzajów.", False),
    ("5_Model_vs_Księgi: dane historyczne modelu (II SP, kol. F–H) a księgi, te same okresy.", False),
    ("", False),
    ("Metoda: wartości pobrane z modelu (wyliczone wartości komórek) i z Koszty.xlsx. W księgach pominięto konta rozliczeniowe 503-xx-xx-00000 (przeksięgowanie na koszt własny); "
     "kwota = Obroty Wn − Obroty Ma. Rozbicie luki na pozycje odtwarza proporcjonalny mechanizm III Abon; sumy zgadzają się z HH13 co do złotówki.", False),
]
for r, (t, b) in enumerate(txt, 1):
    c = ws.cell(r, 1, t)
    c.alignment = Alignment(wrap_text=True, vertical="top")
    if b:
        c.font = Font(bold=True, size=12 if r == 1 else 11)

# ---- Arkusz 1: Przeniesienie
ws = wb.create_sheet("1_Przeniesienie")
header(ws, 1, ["Rok", "Pula", "Przychody abon. woda [HD]", "Przychody abon. ścieki [HE]", "Przychody z abonamentu razem [HF]",
               "Koszty SP w puli [HG]", "Luka = przeniesienie do m³ [HH]", "do wody SW [HI]", "do ścieków SK [HJ]",
               "Pokrycie kosztów abonamentem", "Udział luki w puli", "Klucz woda"],
       [14, 34, 15, 15, 16, 16, 18, 15, 15, 13, 12, 11])
r = 2
for i, lab in enumerate(LATA_T):
    a = abon[i]
    rows = [(14, "Odczyt"), (16, "Rozliczenie – korespondencja"), (17, "Rozliczenie – utrzymanie e-BOK"),
            (18, "Rozliczenie – pozostałe koszty"), (15, "Rozliczenie razem"), (19, "Gotowość świadczenia usług"), (13, "RAZEM")]
    for rr, name in rows:
        d = a[rr]
        hi = d["HI"] if rr in (13, 14, 15) else None
        hj = d["HJ"] if rr in (13, 14, 15) else None
        put(ws, r, [lab, name, d["HD"], d["HE"], f"=C{r}+D{r}", d["HG"], f"=F{r}-E{r}", hi, hj,
                    f"=IF(F{r}=0,0,E{r}/F{r})", f"=IF(F{r}=0,0,G{r}/F{r})", f"=IF(G{r}=0,\"\",H{r}/G{r})" if hi is not None else None],
            fmt=[None, None, NUM, NUM, NUM, NUM, NUM, NUM, NUM, PCT, PCT, PCT],
            fill=TOTF if rr == 13 else (SUBF if rr == 15 else None), bold=rr in (13, 15))
        r += 1
    r += 1
ws.cell(r, 1, "Kontrola: suma luki RAZEM = Założenia w. 18 oraz = II SW-AO w. 145+146 + II SK-AO w. 150+151 (sprawdzone w skrypcie).").font = Font(italic=True)
r += 1
ws.cell(r, 1, "Uwaga: przychody i koszty w kol. C–F pochodzą z III Abon i obejmują wszystkich odbiorców (AO, ATO, AP); luka trafia wyłącznie do arkuszy AO.").font = Font(italic=True)
r += 2
ws.cell(r, 1, "Zestawienie z przeniesieniem wodomierzy SW → SP (Założenia w. 17)").font = B
r += 1
header(ws, r, ["Rok", "Pozycja", "Kwota"])
r += 1
for i, lab in enumerate(LATA_T):
    put(ws, r, [lab, "Przeniesienie SP → SW/SK (Założenia w. 18)", abon[i][13]["HH"]]); r += 1
    put(ws, r, [lab, "Wodomierze + robocizna OiM: SW → SP (Założenia w. 17)", -zal_wodomierze[i]]); r += 1
    put(ws, r, [lab, "Saldo netto: przepływ kosztów do cen za m³", f"=C{r-2}+C{r-1}"], fill=TOTF, bold=True); r += 1
ws.freeze_panes = "C2"

# ---- Arkusz 2: rozbicie na pozycje
ws = wb.create_sheet("2_Rozbicie_pozycje")
header(ws, 1, ["Rok", "Pula", "Arkusz modelu", "Obszar", "Grupa rodzajowa", "Pozycja kosztowa", "Koszt w puli",
               "Przeniesienie do m³", "w tym woda (SW)", "w tym ścieki (SK)", "% pozycji przeniesiony"],
       [13, 12, 14, 11, 34, 60, 14, 15, 14, 14, 12])
r = 2
for x in rozbicie:
    i, pula, sh, ob, g, n, k, l, w, s = x
    put(ws, r, [LATA_T[i], pula, sh, ob, g, n, k, l, w, s, f"=IF(G{r}=0,0,H{r}/G{r})"],
        fmt=[None] * 6 + [NUM] * 4 + [PCT])
    r += 1
last = r - 1
put(ws, r, ["RAZEM (lata 1–3)", "", "", "", "", "", f"=SUM(G2:G{last})", f"=SUM(H2:H{last})", f"=SUM(I2:I{last})", f"=SUM(J2:J{last})", ""],
    fill=TOTF, bold=True)
ws.auto_filter.ref = f"A1:K{last}"
ws.freeze_panes = "G2"

# ---- Arkusz 3: zestawienie wg grup rodzajowych i obszarów
ws = wb.create_sheet("3_Rozbicie_rodzaje")
grupy = ["Amortyzacja", "Wynagrodzenia z narzutami", "Materiały", "Energia", "Usługi obce", "Pozostałe koszty",
         "Koszty wydziałowe i działów pomocniczych", "Koszty ogólnozakładowe (551-71)"]
cols = ["Pula / grupa rodzajowa"]
for lab in LATA_T:
    cols += [f"{lab}: koszt", f"{lab}: do m³", f"{lab}: woda", f"{lab}: ścieki"]
header(ws, 1, cols, [42] + [13] * 12)
r = 2
for pula in ["Odczyt", "Rozliczenie"]:
    ws.cell(r, 1, pula).font = B
    ws.cell(r, 1).fill = SUBF
    r += 1
    first = r
    for g in grupy:
        vals = [g]
        has = False
        for i in range(3):
            sel = [x for x in rozbicie if x[0] == i and x[1] == pula and x[4] == g]
            vals += [sum(x[6] for x in sel), sum(x[7] for x in sel), sum(x[8] for x in sel), sum(x[9] for x in sel)]
            has = has or bool(sel)
        if has:
            put(ws, r, vals)
            r += 1
    put(ws, r, [f"Razem {pula.lower()}"] + [f"=SUM({get_column_letter(c)}{first}:{get_column_letter(c)}{r-1})" for c in range(2, 14)],
        fill=SUBF, bold=True)
    r += 2
r += 1
ws.cell(r, 1, "Odczyt według obszaru kosztów (gdzie powstaje koszt, a gdzie trafia luka)").font = B
r += 1
header(ws, r, ["Obszar (arkusz SP)"] + sum([[f"{lab}: koszt", f"{lab}: luka", "trafia do", ""] for lab in LATA_T], []))
r += 1
for sh in SP_ODCZYT:
    vals = [f"{OBSZAR[sh]} ({sh})"]
    for i in range(3):
        sel = [x for x in rozbicie if x[0] == i and x[2] == sh]
        vals += [sum(x[6] for x in sel), sum(x[7] for x in sel), "II SW-AO / II SK-AO", None]
    put(ws, r, vals)
    r += 1

# ---- Arkusz 4: księgi
ws = wb.create_sheet("4_Księgi_SP")
cols = ["Pula (model)", "Dział (konto)", "Obszar", "Grupa rodzajowa", "Konto", "Nazwa"] + LATA_H
header(ws, 1, cols, [26, 30, 14, 34, 20, 60, 16, 16, 16])
agg = defaultdict(lambda: [0.0, 0.0, 0.0])
for i, dz, ob, g, k, n, kw in ksiegi:
    agg[(dz, ob, g, k, n)][i] += kw
r = 2
for (dz, ob, g, k, n), vals in sorted(agg.items()):
    if all(abs(x) < 0.5 for x in vals):
        continue
    put(ws, r, [POOL_OF_DZIAL[dz], DZIAL[dz], OBSZAR_KS.get(ob, ob), g, k, n] + vals)
    r += 1
last = r - 1
put(ws, r, ["RAZEM 503-4x", "", "", "", "", ""] + [f"=SUM({c}2:{c}{last})" for c in "GHI"], fill=TOTF, bold=True)
r += 2
ws.cell(r, 1, "Koszty ogólnozakładowe rozliczone na abonament (Obroty Ma)").font = B
r += 1
for kk, nm in [("551-71-72143", "Koszt własny – abonament woda"), ("551-71-72243", "Koszt własny – abonament kanalizacja")]:
    put(ws, r, ["Rozliczenie", "551-71", "", "Koszty ogólnozakładowe (551-71)", kk, nm] + [ogolne[(i, kk)] for i in range(3)])
    r += 1
ws.auto_filter.ref = f"A1:I{last}"
ws.freeze_panes = "G2"

# ---- Arkusz 5: model vs księgi (dane historyczne)
ws = wb.create_sheet("5_Model_vs_Księgi")
cols = ["Pula", "Grupa rodzajowa"]
for lab in LATA_H:
    cols += [f"{lab}: model", f"{lab}: księgi", f"{lab}: różnica"]
header(ws, 1, cols, [26, 40] + [14] * 9)
r = 2
mapping = {"Odczyt": ["41"], "Rozliczenie (42+43)": ["42", "43"], "BOK (44) – poza pulą abonamentu": ["44"], "Deszczówka (45) – poza abonamentem": ["45"]}
for pula, dzs in mapping.items():
    ws.cell(r, 1, pula).font = B
    ws.cell(r, 1).fill = SUBF
    r += 1
    first = r
    sheets = SP_ODCZYT if pula == "Odczyt" else ([SP_ROZL] if pula.startswith("Rozl") else [])
    for g in grupy:
        vals = [pula, g]
        has = False
        for i, col in enumerate(COL_H):
            m = sum(p[3][col] for s in sheets for p in POZ[s] if p[1] == g)
            kq = sum(x[6] for x in ksiegi if x[0] == i and x[1] in dzs and x[3] == g)
            if g == "Koszty ogólnozakładowe (551-71)" and pula.startswith("Rozl"):
                kq = ogolne[(i, "551-71-72143")] + ogolne[(i, "551-71-72243")]
            has = has or abs(m) > 0.5 or abs(kq) > 0.5
            vals += [m, kq, None]
        if has:
            for j in range(3):
                c = 3 + j * 3
                vals[c + 1] = f"={get_column_letter(c+1)}{r}-{get_column_letter(c)}{r}"
            put(ws, r, vals)
            r += 1
    put(ws, r, [f"Razem: {pula}", ""] + [f"=SUM({get_column_letter(c)}{first}:{get_column_letter(c)}{r-1})" for c in range(3, 12)],
        fill=SUBF, bold=True)
    r += 2
ws.cell(r, 1, "Model: II SP O-AO/ATO/AP i II SP R, kol. F/G/H (dane historyczne). Księgi: Koszty.xlsx, dwa półrocza na rok. "
              "Różnica = księgi − model. Grupy kont przypisano wg segmentu rodzajowego (400 amortyzacja, 411 materiały, 42x usługi, 430/433/435 + 64006/64008 wynagrodzenia, 53xxx działy pomocnicze).").alignment = Alignment(wrap_text=False)
ws.freeze_panes = "C2"

OUT.parent.mkdir(parents=True, exist_ok=True)
wb.save(OUT)
print("Zapisano:", OUT)
for i, lab in enumerate(LATA_T):
    a = abon[i]
    print(f"{lab}: pula {a[13]['HG']:,.0f}  przychód {a[13]['HF']:,.0f}  luka {a[13]['HH']:,.0f}  woda {a[13]['HI']:,.0f}  ścieki {a[13]['HJ']:,.0f}")
