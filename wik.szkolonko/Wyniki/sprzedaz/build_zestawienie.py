"""Buduje Zestawienie_sprzedazy.xlsx z dwóch raportów PDF (zadanie 2 / pkt 4–5 klienta)."""
import os
from collections import OrderedDict
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter as L

from parse_sprzedaz import parse

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PDF_A = os.path.join(ROOT, "Sprzedaż", "Sprzedaż - wszystko razem w tym 3 wsie z Prószkowa.pdf")
PDF_B = os.path.join(ROOT, "Sprzedaż", "Sprzedaż - tylko 3 wsie z Prószkowa.pdf")
OUT = os.path.join(os.path.dirname(__file__), "Zestawienie_sprzedazy_WiK_2023-2026.xlsx")

# ---------- słowniki ----------
T_OP, T_TU, T_PR = "Taryfa Opole", "Taryfa Turawa", "Taryfa Prószków"
HURT, ATO, OPAD, NIEP = "Hurt (poza 3 grupami)", "Taryfa ATO – Tarnów Op. i Izbicko (poza 3 grupami)", \
    "Wody opadowe (poza zakresem)", "Nieprzypisane – gmina <PUSTE>"
GRUPY = [T_OP, T_TU, T_PR]
POZOSTALE = [HURT, ATO, OPAD, NIEP]
GMINA_TARYFA = {
    "Opole - miasto": T_OP, "Komprachcice - gm. wiejska": T_OP, "Prószków - gm. miejsko-wiejska": T_OP,
    "Turawa - gm. wiejska": T_TU,
    "Tarnów Opolski - gm. wiejska": ATO, "Izbicko - gm. wiejska": ATO,
    "Dąbrow a - gm. wiejska": HURT, "Łubniany - gm. wiejska": HURT,
    "<PUSTE>": NIEP,
}
USLUGA = {
    "Dostarczenie wody": ("Woda", "Opłata za 1 m³"),
    "Abonament woda": ("Woda", "Abonament"),
    "Odprowadzenie ścieków": ("Ścieki", "Opłata za 1 m³"),
    "Abonament ścieki": ("Ścieki", "Abonament"),
    "Odprowadzenie wód opadowych": ("Wody opadowe", "Opłata"),
}
OKRESY = OrderedDict([
    ("XII 2023 – VII 2024", 8),
    ("VIII 2024 – VII 2025", 12),
    ("VIII 2025 – VII 2026", 12),
    ("VIII – X 2026", 3),
])
MIES = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]
PDF_RAZEM_A = {  # wiersze "Razem <asortyment>" z pliku (a): ilość, netto, VAT, brutto
    "Odprowadzenie wód opadowych": (10868389.2681, 56127284.45, 4490175.38, 60617459.83),
    "Odprowadzenie ścieków": (24356163.5, 216060759.58, 17284860.43, 233345620.01),
    "Dostarczenie wody": (22759537.7, 109202038.34, 8736192.21, 117938230.55),
    "Abonament woda": (365586.4, 2586218.14, 206501.96, 2792720.10),
    "Abonament ścieki": (443164.2, 2973720.16, 237196.87, 3210917.03),
}
PDF_RAZEM_B = {
    "Odprowadzenie ścieków": (65045.2, 539913.83, 43193.04, 583106.87),
    "Abonament ścieki": (3388.0, 42086.40, 3368.11, 45454.51),
}
PDF_SUMA_A = (386950020.67, 30954926.85, 417904947.52)
PDF_SUMA_B = (582000.23, 46561.15, 628561.38)


def okres_taryfowy(rok, mies):
    k = rok * 100 + mies
    if k <= 202407: return "XII 2023 – VII 2024"
    if k <= 202507: return "VIII 2024 – VII 2025"
    if k <= 202607: return "VIII 2025 – VII 2026"
    return "VIII – X 2026"


def grupa_odb(g):
    # "<PUSTE>" w kryterium SUMIFS działa jak operator "<" – zamieniamy na neutralną etykietę
    return (g or "").replace("indyw idualni", "indywidualni").replace("<PUSTE>", "(puste w UNISOFT)")


# ---------- dane ----------
A, _, pa = parse(PDF_A)
B, _, pb = parse(PDF_B)
assert not pa and not pb
rows = []
for src, recs, mode in (("A – sprzedaż pełna", A, "A"), ("B – 3 wsie (Prószków)", B, "B+"),
                        ("B – wyłączenie 3 wsi z taryfy Opole", B, "B-")):
    for r in recs:
        sign = -1 if mode == "B-" else 1
        usl, skl = USLUGA[r["asortyment"]]
        if mode == "A":
            kat = OPAD if usl == "Wody opadowe" else GMINA_TARYFA[r["gmina"]]
            if kat == T_OP and r["grupa"].startswith("Hurt"):
                kat = HURT
            gm = r["gmina"]
        elif mode == "B+":
            kat, gm = T_PR, "Prószków – Ligota Prószkowska, Jaśkowice, Przysiecz"
        else:
            kat, gm = T_OP, r["gmina"]
        rows.append([src, r["linia"], r["asortyment"], r["rok"], r["miesiac"],
                     f"{r['rok']}-{r['miesiac']:02d}", okres_taryfowy(r["rok"], r["miesiac"]),
                     grupa_odb(gm.replace("Dąbrow a", "Dąbrowa")), grupa_odb(r["grupa"]), kat, usl, skl,
                     sign * r["ilosc"], r["cena"], sign * r["netto"], sign * r["vat"], sign * r["brutto"]])
rows.sort(key=lambda x: (x[0] != "A – sprzedaż pełna", x[3], x[4], x[2], x[7], x[8], x[13]))
N = len(rows) + 1  # ostatni wiersz danych
miesiace = sorted({(r[3], r[4]) for r in rows})

# ---------- style ----------
F = "Arial"
f_norm = Font(name=F, size=10)
f_bold = Font(name=F, size=10, bold=True)
f_head = Font(name=F, size=10, bold=True, color="FFFFFF")
f_title = Font(name=F, size=14, bold=True)
f_input = Font(name=F, size=10, color="0000FF")
f_link = Font(name=F, size=10, color="008000")
f_note = Font(name=F, size=9, italic=True, color="555555")
fill_head = PatternFill("solid", fgColor="1F4E78")
fill_grp = PatternFill("solid", fgColor="D9E1F2")
fill_sub = PatternFill("solid", fgColor="F2F2F2")
fill_key = PatternFill("solid", fgColor="FFFF00")
thin = Side(style="thin", color="BFBFBF")
box = Border(top=thin, bottom=thin, left=thin, right=thin)
NF_Q = '#,##0.0;-#,##0.0;"-"'
NF_ZL = '#,##0.00;-#,##0.00;"-"'
NF_C = '#,##0.00;-#,##0.00;"-"'
NF_INT = '#,##0;-#,##0;"-"'
wrap = Alignment(wrap_text=True, vertical="top")
center = Alignment(horizontal="center", vertical="center", wrap_text=True)

wb = Workbook()


def style_all(ws):
    for row in ws.iter_rows():
        for c in row:
            if c.font == Font() or c.font.name != F:
                c.font = Font(name=F, size=c.font.size if c.font.size and c.font.size != 11 else 10,
                              bold=c.font.bold, italic=c.font.italic, color=c.font.color)


def header(ws, r, c, text, width=None):
    cell = ws.cell(r, c, text)
    cell.font, cell.fill, cell.alignment, cell.border = f_head, fill_head, center, box
    if width:
        ws.column_dimensions[L(c)].width = width
    return cell


# kolumny w arkuszu Dane
D = {k: f"Dane!${col}$2:${col}${N}" for k, col in
     dict(src="A", asort="C", rok="D", mies="E", okres="F", otar="G", gmina="H", godb="I",
          kat="J", usl="K", skl="L", q="M", net="O", vat="P", bru="Q").items()}

# ================= Opis =================
ws0 = wb.active
ws0.title = "Opis"
ws0.column_dimensions["A"].width = 3
ws0.column_dimensions["B"].width = 42
ws0.column_dimensions["C"].width = 16
ws0.column_dimensions["D"].width = 90
ws0["B1"] = "WiK Opole – zestawienie sprzedaży wody i ścieków wg grup taryfowych"
ws0["B1"].font = f_title
ws0["B2"] = "Źródło: raporty UNISOFT „Sprzedaż ilościowo-wartościowa wg grup” (W04a, cena netto) z 11.12.2026 – plik (a) sprzedaż pełna, plik (b) 3 wsie gminy Prószków."
ws0["B2"].font = f_note
r = 4
ws0.cell(r, 2, "Parametry").font = f_bold
r += 1
ws0.cell(r, 2, "Okres rozliczeniowy abonamentu [m-ce]")
c = ws0.cell(r, 3, 2)
c.font, c.fill = f_input, fill_key
ws0.cell(r, 4, "Założenie z modelu taryfowego: arkusz 'III Abon 1' w. 12 oraz 'I Wolumeny ' w. 7 (okres rozliczeniowy = 2 m-ce dla wszystkich grup).")
PARAM_OKRES = "Opis!$C$5"
r += 2
ws0.cell(r, 2, "Przypisanie do grup taryfowych").font = f_bold
r += 1
for t, opis in [
    (T_OP, "Gminy: Opole-miasto, Komprachcice, Prószków; bez odbiorców hurtowych (grupa 'Hurt Woda/Ścieki'); "
           "MINUS cała sprzedaż z pliku (b) – 3 wsie (Ligota Prószkowska, Jaśkowice, Przysiecz)."),
    (T_TU, "Gmina Turawa (część miejscowości Zawada) – wszystkie grupy odbiorców z pliku (a)."),
    (T_PR, "Ligota Prószkowska, Jaśkowice, Przysiecz – dane z pliku (b). WiK świadczy tu wyłącznie odprowadzanie ścieków "
           "(w pliku (b) brak wody i abonamentu za wodę – zgodnie z modelem: 'nie dotyczy – brak usług zbiorowego zaopatrzenia w wodę')."),
    (HURT, "Grupy 'Hurt Woda' / 'Hurt Ścieki' (Opole-miasto, Komprachcice) oraz gminy Dąbrowa i Łubniany (wyłącznie hurt ścieków). "
           "Model taryfowy ujmuje hurt w osobnym bloku ('I Wolumeny ': kolumna 'Hurt')."),
    (ATO, "Gminy Tarnów Opolski i Izbicko – w modelu osobna Aglomeracja Tarnów Opolski (ATO), poza trzema grupami z zadania."),
    (OPAD, "Asortyment 'Odprowadzenie wód opadowych' – nie wchodzi do zadania; pokazany tylko do uzgodnienia z sumą raportu."),
    (NIEP, "Pozycje z pustą gminą w systemie (korekty) – kwoty marginalne, do wyjaśnienia z działem sprzedaży."),
]:
    ws0.cell(r, 2, t).font = f_bold
    ws0.cell(r, 4, opis).alignment = wrap
    r += 1
r += 1
ws0.cell(r, 2, "Okresy w zestawieniu").font = f_bold
r += 1
OPIS_OKRES_ROW = r
for k, m in OKRESY.items():
    ws0.cell(r, 2, k)
    c = ws0.cell(r, 3, m); c.font = f_input
    ws0.cell(r, 4, "liczba miesięcy fakturowania w okresie (dzielnik do szacunku liczby odbiorców)")
    r += 1
r += 1
ws0.cell(r, 2, "Uwagi i ustalenia do wyjaśnienia z klientem").font = f_bold
r += 1
uwagi = [
    "1. ZAKRES OKRESU: zlecenie mówi o VIII 2023 – VII 2026, ale oba raporty PDF obejmują faktury z XII 2023 – X 2026 "
    "(parametr 'Okres faktur' w nagłówku raportu). Brakuje VIII–XI 2023, a VIII–X 2026 wykracza poza okres. "
    "Dlatego pełne 12-miesięczne lata taryfowe to tylko VIII 2024 – VII 2025 i VIII 2025 – VII 2026; okresy skrajne pokazano osobno. "
    "Do uzupełnienia wydruk za VIII–XI 2023.",
    "2. OKRES FAKTURY ≠ OKRES ZUŻYCIA: raport grupuje wg miesiąca wystawienia faktury. Przy rozliczeniu co 2 m-ce sprzedaż w miesiącu "
    "jest nierównomierna (np. 3 wsie fakturowane są nie w każdym miesiącu), dlatego analizę należy prowadzić na sumach okresowych.",
    "3. WODA tylko w Opolu i Turawie: w pliku (a) 'Dostarczenie wody' i 'Abonament woda' występują wyłącznie dla gmin Opole-miasto i Turawa. "
    "Komprachcice i Prószków to u WiK wyłącznie ścieki (sprzedaż wody w tych gminach jest zaksięgowana pod 'Opole - miasto' albo nie istnieje – do potwierdzenia).",
    "4. HURT: odbiorcy hurtowi (grupy 'Hurt…') zostali wyłączeni z taryfy Opole, zgodnie z modelem taryfowym. "
    "Jeśli klient chce mieć hurt w grupie Opole, wystarczy dodać wiersze 'Hurt' z arkusza Zestawienie.",
    "5. LICZBA ODBIORCÓW (szacunek): metoda z modelu taryfowego ('I Wolumeny ' w. 23/73): "
    "liczba odbiorców = ilość naliczonych abonamentów w okresie / liczba miesięcy × okres rozliczeniowy (2). "
    "Dla okresów skrajnych (8 i 3 m-ce) szacunek jest mniej wiarygodny, bo cykle rozliczeń nie domykają się. "
    "Liczba abonamentów bywa ułamkowa (abonament naliczany proporcjonalnie, np. przy zmianie taryfy lub umowy).",
    "6. KOREKTY: raport zawiera korekty z ujemnymi ilościami i wartościami. Ujęto je w miesiącu faktury korygującej, tak jak w raporcie.",
    "7. KONTROLA: każdy wiersz cenowy uzgodniono z sumami pośrednimi raportu (grupa/gmina/okres/asortyment) – 0 różnic; "
    "sumy końcowe – arkusz 'Uzgodnienie'.",
    "8. ZGODNOŚĆ Z MODELEM TARYFOWYM: wolumeny 'Wykonanie' w arkuszu 'I Wolumeny ' modelu są identyczne z PDF dla lat "
    "'1-12' = VIII 2025 – VII 2026 i '13-24' = VIII 2024 – VII 2025 (woda i abonamenty Opole, Turawa, Prószków). To potwierdza przyjęte przypisanie gmin, "
    "wyłączenie hurtu i 3 wsi. Rok '25-36' w modelu odpowiada więc VIII 2023 – VII 2024, którego PDF nie obejmuje w całości. "
    "Różnice: ścieki Opole (model zawiera dodatkowo wolumeny przekroczeń) oraz hurt ścieków za '1-12' (model ujmuje szerszy zakres hurtu).",
]
for u in uwagi:
    ws0.merge_cells(start_row=r, start_column=2, end_row=r, end_column=4)
    c = ws0.cell(r, 2, u); c.alignment = wrap
    ws0.row_dimensions[r].height = 42
    r += 1
r += 1
ws0.cell(r, 2, "Arkusze").font = f_bold
r += 1
for n, o in [("Zestawienie", "główne zestawienie: 3 grupy taryfowe × woda/ścieki × opłata za m³ / abonament, wg okresów + szacunek liczby odbiorców"),
             ("Miesięcznie", "to samo w układzie miesięcznym (wg miesiąca faktury)"),
             ("Wg grup odbiorców", "rozbicie na gminy i grupy odbiorców (indywidualni / uspołecznieni / przemysł / hurt)"),
             ("Uzgodnienie", "kontrola sum z raportami PDF, kontrola wyłączenia 3 wsi, porównanie z wolumenami w modelu taryfowym"),
             ("Dane", "wszystkie pozycje odczytane z PDF (wiersz = cena jednostkowa); arkusz źródłowy dla formuł")]:
    ws0.cell(r, 2, n).font = f_link
    ws0.cell(r, 4, o)
    r += 1
ws0.cell(r + 1, 2, "Legenda: niebieska czcionka – dane wpisane ręcznie / parametry; żółte tło – kluczowe założenie; czarna – formuły.").font = f_note

# ================= Dane =================
wsd = wb.create_sheet("Dane")
heads = ["Źródło", "Linia w PDF (tekst)", "Asortyment", "Rok", "Miesiąc", "Okres faktury", "Okres zestawienia",
         "Gmina", "Grupa odbiorców (grupa taryfy w UNISOFT)", "Grupa taryfowa (zestawienie)", "Usługa", "Składnik",
         "Ilość", "Cena netto", "Wartość netto [zł]", "VAT [zł]", "Wartość brutto [zł]"]
widths = [30, 9, 24, 6, 8, 10, 20, 34, 32, 40, 12, 14, 14, 10, 16, 14, 16]
for i, (h, w) in enumerate(zip(heads, widths), 1):
    header(wsd, 1, i, h, w)
for i, row in enumerate(rows, 2):
    for j, v in enumerate(row, 1):
        c = wsd.cell(i, j, v)
        c.font = f_norm
    wsd.cell(i, 13).number_format = NF_Q
    wsd.cell(i, 14).number_format = '#,##0.00###'
    for j in (15, 16, 17):
        wsd.cell(i, j).number_format = NF_ZL
wsd.freeze_panes = "A2"
wsd.auto_filter.ref = f"A1:Q{N}"


def sumifs(field, **crit):
    parts = [D[field]]
    for k, v in crit.items():
        parts += [D[k], v]
    return "SUMIFS(" + ",".join(parts) + ")"


# ================= Zestawienie =================
ws = wb.create_sheet("Zestawienie", 1)
ws.column_dimensions["A"].width = 46
ws.column_dimensions["B"].width = 12
ncol = len(OKRESY) + 1
for i in range(ncol):
    ws.column_dimensions[L(3 + i)].width = 17
ws["A1"] = "Zestawienie sprzedaży wg grup taryfowych – woda i ścieki, opłata za 1 m³ i abonament (wartości netto)"
ws["A1"].font = f_title
ws["A2"] = "Okres wg miesiąca faktury. Dane: arkusz 'Dane' (formuły SUMIFS). Szacunek odbiorców wg metody modelu taryfowego – patrz Opis, uwaga 5."
ws["A2"].font = f_note
HR = 4
header(ws, HR, 1, "Pozycja")
header(ws, HR, 2, "Jedn.")
for i, k in enumerate(OKRESY):
    header(ws, HR, 3 + i, k)
header(ws, HR, 3 + len(OKRESY), "Razem XII 2023 – X 2026")
# wiersz liczby miesięcy
ws.cell(HR + 1, 1, "Liczba miesięcy w okresie").font = f_note
ws.cell(HR + 1, 2, "m-ce").font = f_note
op_rows = {k: 0 for k in OKRESY}
opis_start = OPIS_OKRES_ROW
for i, k in enumerate(OKRESY):
    c = ws.cell(HR + 1, 3 + i, f"=Opis!$C${opis_start + i}")
    c.font = f_link
    c.number_format = "0"
cR = 3 + len(OKRESY)
ws.cell(HR + 1, cR, f"=SUM({L(3)}{HR + 1}:{L(cR - 1)}{HR + 1})").number_format = "0"
MROW = HR + 1


def okres_crit(col):
    return f"{L(col)}${HR}"


r = HR + 3
summary_rows = {}  # (grupa, usluga, skladnik, miara) -> row
for g in GRUPY:
    ws.cell(r, 1, g.upper()).font = f_bold
    for cc in range(1, cR + 1):
        ws.cell(r, cc).fill = fill_grp
    r += 1
    first_val_rows = []
    for usl in ("Woda", "Ścieki"):
        ws.cell(r, 1, usl).font = f_bold
        r += 1
        # opłata za m3
        rq, rn = r, r + 1
        ws.cell(rq, 1, "   Opłata za 1 m³ – wolumen"); ws.cell(rq, 2, "m³")
        ws.cell(rn, 1, "   Opłata za 1 m³ – wartość netto"); ws.cell(rn, 2, "zł")
        ws.cell(rn + 1, 1, "   Średnia cena netto za 1 m³"); ws.cell(rn + 1, 2, "zł/m³")
        ra_q, ra_n, ra_o = rn + 2, rn + 3, rn + 4
        ws.cell(ra_q, 1, "   Abonament – liczba naliczonych abonamentów"); ws.cell(ra_q, 2, "szt.")
        ws.cell(ra_n, 1, "   Abonament – wartość netto"); ws.cell(ra_n, 2, "zł")
        ws.cell(ra_o, 1, "   Szacunkowa średnia liczba odbiorców"); ws.cell(ra_o, 2, "odb.")
        rt = ra_o + 1
        ws.cell(rt, 1, f"   Razem {usl.lower()} – wartość netto").font = f_bold
        ws.cell(rt, 2, "zł")
        for i, k in enumerate(list(OKRESY) + [None]):
            col = 3 + i
            oc = {} if k is None else {"otar": okres_crit(col)}
            base = dict(kat=f'"{g}"', usl=f'"{usl}"')
            ws.cell(rq, col, "=" + sumifs("q", **base, skl='"Opłata za 1 m³"', **oc)).number_format = NF_Q
            ws.cell(rn, col, "=" + sumifs("net", **base, skl='"Opłata za 1 m³"', **oc)).number_format = NF_ZL
            ws.cell(rn + 1, col, f"=IF({L(col)}{rq}=0,0,{L(col)}{rn}/{L(col)}{rq})").number_format = '0.00;-0.00;"-"'
            ws.cell(ra_q, col, "=" + sumifs("q", **base, skl='"Abonament"', **oc)).number_format = NF_Q
            ws.cell(ra_n, col, "=" + sumifs("net", **base, skl='"Abonament"', **oc)).number_format = NF_ZL
            ws.cell(ra_o, col, f"=IF({L(col)}${MROW}=0,0,{L(col)}{ra_q}/{L(col)}${MROW}*{PARAM_OKRES})").number_format = NF_INT
            ws.cell(rt, col, f"={L(col)}{rn}+{L(col)}{ra_n}").number_format = NF_ZL
            ws.cell(rt, col).font = f_bold
            ws.cell(rt, col).fill = fill_sub
        ws.cell(rt, 1).fill = fill_sub; ws.cell(rt, 2).fill = fill_sub
        summary_rows[(g, usl)] = dict(q=rq, n=rn, aq=ra_q, an=ra_n, o=ra_o, t=rt)
        first_val_rows.append(rt)
        r = rt + 1
    ws.cell(r, 1, f"RAZEM {g} – wartość netto").font = f_bold
    ws.cell(r, 2, "zł")
    for col in range(3, cR + 1):
        c = ws.cell(r, col, "=" + "+".join(f"{L(col)}{x}" for x in first_val_rows))
        c.number_format, c.font, c.fill = NF_ZL, f_bold, fill_grp
    ws.cell(r, 1).fill = fill_grp; ws.cell(r, 2).fill = fill_grp
    summary_rows[(g, "RAZEM")] = r
    r += 2
# razem 3 grupy
ws.cell(r, 1, "RAZEM 3 GRUPY TARYFOWE – wartość netto").font = f_bold
for col in range(3, cR + 1):
    c = ws.cell(r, col, "=" + "+".join(f"{L(col)}{summary_rows[(g, 'RAZEM')]}" for g in GRUPY))
    c.number_format, c.font = NF_ZL, f_bold
ws.cell(r, 2, "zł")
R3 = r
r += 2
ws.cell(r, 1, "POZOSTAŁA SPRZEDAŻ Z PLIKU (a) – poza trzema grupami (do uzgodnienia sumy)").font = f_bold
for cc in range(1, cR + 1):
    ws.cell(r, cc).fill = fill_grp
r += 1
pz_rows = []
for p in POZOSTALE:
    for usl, skl in (("Woda", "Opłata za 1 m³"), ("Woda", "Abonament"), ("Ścieki", "Opłata za 1 m³"),
                     ("Ścieki", "Abonament"), ("Wody opadowe", "Opłata")):
        has = any(x[9] == p and x[10] == usl and x[11] == skl for x in rows)
        if not has:
            continue
        ws.cell(r, 1, f"   {p}: {usl} – {skl.lower()} – wartość netto").alignment = Alignment(wrap_text=False)
        ws.cell(r, 2, "zł")
        for i, k in enumerate(list(OKRESY) + [None]):
            col = 3 + i
            oc = {} if k is None else {"otar": okres_crit(col)}
            ws.cell(r, col, "=" + sumifs("net", kat=f'"{p}"', usl=f'"{usl}"', skl=f'"{skl}"', **oc)).number_format = NF_ZL
        pz_rows.append(r)
        r += 1
ws.cell(r, 1, "RAZEM sprzedaż netto (3 grupy + pozostała)").font = f_bold
ws.cell(r, 2, "zł")
for col in range(3, cR + 1):
    c = ws.cell(r, col, f"={L(col)}{R3}+SUM({L(col)}{pz_rows[0]}:{L(col)}{pz_rows[-1]})")
    c.number_format, c.font = NF_ZL, f_bold
RTOT = r
r += 1
ws.cell(r, 1, "Kontrola: suma netto wg raportu (a) „RAZEM SPRZEDAŻ”")
c = ws.cell(r, cR, PDF_SUMA_A[0]); c.font = f_input; c.number_format = NF_ZL
c.comment = Comment("Źródło: plik (a), str. 161, wiersz 'RAZEM SPRZEDAŻ' – wartość netto.", "Analiza")
r += 1
ws.cell(r, 1, "Różnica (powinna wynosić 0)").font = f_bold
c = ws.cell(r, cR, f"=ROUND({L(cR)}{RTOT}-{L(cR)}{r - 1},2)"); c.number_format = NF_ZL; c.font = f_bold
for row in ws.iter_rows(min_row=HR + 1, max_row=r):
    for c in row:
        c.border = box
        if c.font.name != F:
            c.font = Font(name=F, size=10, bold=c.font.bold, color=c.font.color)
ws.freeze_panes = ws.cell(HR + 1, 3)

# ================= Miesięcznie =================
wm = wb.create_sheet("Miesięcznie", 2)
wm["A1"] = "Sprzedaż miesięczna wg miesiąca faktury – 3 grupy taryfowe (wartości netto)"
wm["A1"].font = f_title
measures = [("Woda", "Opłata za 1 m³", "q", "Woda m³"), ("Woda", "Opłata za 1 m³", "net", "Woda m³ – netto zł"),
            ("Woda", "Abonament", "q", "Abon. woda szt."), ("Woda", "Abonament", "net", "Abon. woda – netto zł"),
            ("Ścieki", "Opłata za 1 m³", "q", "Ścieki m³"), ("Ścieki", "Opłata za 1 m³", "net", "Ścieki m³ – netto zł"),
            ("Ścieki", "Abonament", "q", "Abon. ścieki szt."), ("Ścieki", "Abonament", "net", "Abon. ścieki – netto zł")]
header(wm, 3, 1, "Okres faktury", 12)
header(wm, 4, 1, "")
header(wm, 3, 2, "Okres zestawienia", 20)
header(wm, 4, 2, "")
col = 3
for g in GRUPY:
    ms = [m for m in measures if not (g == T_PR and m[0] == "Woda")]
    wm.merge_cells(start_row=3, start_column=col, end_row=3, end_column=col + len(ms) - 1)
    header(wm, 3, col, g)
    for m in ms:
        header(wm, 4, col, m[3], 14)
        col += 1
wm.row_dimensions[4].height = 30
r = 5
for (y, m) in miesiace:
    wm.cell(r, 1, f"{y}-{m:02d}")
    wm.cell(r, 2, okres_taryfowy(y, m))
    col = 3
    for g in GRUPY:
        ms = [mm for mm in measures if not (g == T_PR and mm[0] == "Woda")]
        for usl, skl, fld, _ in ms:
            c = wm.cell(r, col, "=" + sumifs(fld, kat=f'"{g}"', usl=f'"{usl}"', skl=f'"{skl}"', okres=f"$A{r}"))
            c.number_format = NF_Q if fld == "q" else NF_ZL
            col += 1
    r += 1
wm.cell(r, 1, "RAZEM").font = f_bold
for cc in range(3, col):
    c = wm.cell(r, cc, f"=SUM({L(cc)}5:{L(cc)}{r - 1})")
    c.font = f_bold
    c.number_format = wm.cell(r - 1, cc).number_format
    c.fill = fill_sub
for row in wm.iter_rows(min_row=5, max_row=r):
    for c in row:
        c.border = box
        if c.font.name != F:
            c.font = Font(name=F, size=10, bold=c.font.bold)
wm.freeze_panes = "C5"

# ================= Wg grup odbiorców =================
wg = wb.create_sheet("Wg grup odbiorców", 3)
wg["A1"] = "Rozbicie sprzedaży na gminy i grupy odbiorców (ilość i wartość netto)"
wg["A1"].font = f_title
wg["A2"] = ("Wiersze 'Prószków - gm. miejsko-wiejska' w taryfie Opole są już pomniejszone o 3 wsie (plik b). "
            "Ilość: m³ dla opłat za 1 m³, szt. dla abonamentów.")
wg["A2"].font = f_note
cols = ["Grupa taryfowa", "Gmina", "Grupa odbiorców", "Usługa", "Składnik"]
for i, (h, w) in enumerate(zip(cols, [40, 34, 30, 10, 14]), 1):
    header(wg, 4, i, h, w)
    header(wg, 5, i, "")
col = 6
for k in list(OKRESY) + ["Razem XII 2023 – X 2026"]:
    wg.merge_cells(start_row=4, start_column=col, end_row=4, end_column=col + 1)
    header(wg, 4, col, k)
    header(wg, 5, col, "Ilość", 13)
    header(wg, 5, col + 1, "Netto [zł]", 15)
    col += 2
order = {k: i for i, k in enumerate(GRUPY + POZOSTALE)}
combos = sorted({(x[9], x[7], x[8], x[10], x[11]) for x in rows},
                key=lambda t: (order[t[0]], t[1], t[3], t[4], t[2]))
r = 6
for t in combos:
    for i, v in enumerate(t, 1):
        wg.cell(r, i, v)
    crit = dict(kat=f"$A{r}", gmina=f"$B{r}", godb=f"$C{r}", usl=f"$D{r}", skl=f"$E{r}")
    col = 6
    for k in list(OKRESY) + [None]:
        oc = {} if k is None else {"otar": f'"{k}"'}
        wg.cell(r, col, "=" + sumifs("q", **crit, **oc)).number_format = NF_Q
        wg.cell(r, col + 1, "=" + sumifs("net", **crit, **oc)).number_format = NF_ZL
        col += 2
    r += 1
wg.cell(r, 1, "RAZEM").font = f_bold
for cc in range(7, col, 2):
    c = wg.cell(r, cc, f"=SUM({L(cc)}6:{L(cc)}{r - 1})")
    c.font, c.number_format, c.fill = f_bold, NF_ZL, fill_sub
for row in wg.iter_rows(min_row=6, max_row=r):
    for c in row:
        c.border = box
        if c.font.name != F:
            c.font = Font(name=F, size=10, bold=c.font.bold)
wg.freeze_panes = "F6"
wg.auto_filter.ref = f"A5:{L(col - 1)}{r - 1}"

# ================= Uzgodnienie =================
wu = wb.create_sheet("Uzgodnienie", 4)
wu["A1"] = "Uzgodnienie z raportami PDF i z modelem taryfowym"
wu["A1"].font = f_title
for i, w in enumerate([34, 16, 18, 16, 18, 16, 18, 16, 18], 1):
    wu.column_dimensions[L(i)].width = w
r = 3


def blok(title, src_label, razem, suma):
    global r
    wu.cell(r, 1, title).font = f_bold
    r += 1
    hh = ["Asortyment", "Ilość – PDF", "Netto – PDF [zł]", "Ilość – Dane", "Netto – Dane [zł]",
          "Różnica ilość", "Różnica netto"]
    for i, h in enumerate(hh, 1):
        header(wu, r, i, h)
    r += 1
    r0 = r
    for a, (q, n, v, b) in razem.items():
        wu.cell(r, 1, a)
        for j, val in ((2, q), (3, n)):
            c = wu.cell(r, j, val); c.font = f_input
            c.number_format = NF_Q if j == 2 else NF_ZL
        wu.cell(r, 4, "=" + sumifs("q", src=f'"{src_label}"', asort=f"$A{r}")).number_format = NF_Q
        wu.cell(r, 5, "=" + sumifs("net", src=f'"{src_label}"', asort=f"$A{r}")).number_format = NF_ZL
        wu.cell(r, 6, f"=ROUND(D{r}-B{r},4)").number_format = NF_Q
        wu.cell(r, 7, f"=ROUND(E{r}-C{r},2)").number_format = NF_ZL
        r += 1
    wu.cell(r, 1, "RAZEM SPRZEDAŻ").font = f_bold
    c = wu.cell(r, 3, suma[0]); c.font = f_input; c.number_format = NF_ZL
    wu.cell(r, 5, f"=SUM(E{r0}:E{r - 1})").number_format = NF_ZL
    wu.cell(r, 7, f"=ROUND(E{r}-C{r},2)").number_format = NF_ZL
    wu.cell(r, 7).font = f_bold
    r += 1
    wu.cell(r, 1, f"Wartości PDF wpisane z wierszy 'Razem …' i 'RAZEM SPRZEDAŻ' raportu ({src_label[:1]}).").font = f_note
    r += 2


blok("1. Plik (a) – sprzedaż pełna", "A – sprzedaż pełna", PDF_RAZEM_A, PDF_SUMA_A)
blok("2. Plik (b) – 3 wsie gminy Prószków", "B – 3 wsie (Prószków)", PDF_RAZEM_B, PDF_SUMA_B)

# 3. kontrola wyłączenia: gmina Prószków w (a) vs (b) w każdym miesiącu
wu.cell(r, 1, "3. Kontrola wyłączenia: gmina Prószków w pliku (a) minus 3 wsie z pliku (b) – suma okresu nie może być ujemna").font = f_bold
r += 1
wu.cell(r, 1, "Pozostała część gm. Prószków (taryfa Opole) jest fakturowana w innych miesiącach niż 3 wsie – w miesiącach fakturowania wsi "
              "zostają tam tylko drobne korekty (ujemne). Kontrola dotyczy sumy całego okresu.").font = f_note
r += 1
hh = ["Okres faktury", "Ścieki m³ – gm. Prószków (a)", "Ścieki m³ – 3 wsie (b)", "Ścieki m³ – pozostaje w taryfie Opole",
      "Abon. szt. – gm. Prószków (a)", "Abon. szt. – 3 wsie (b)", "Abon. szt. – pozostaje w taryfie Opole", "Kontrola"]
for i, h in enumerate(hh, 1):
    header(wu, r, i, h)
wu.row_dimensions[r].height = 42
r += 1
r0 = r
G_PR = '"Prószków - gm. miejsko-wiejska"'
for (y, m) in miesiace:
    wu.cell(r, 1, f"{y}-{m:02d}")
    for j, skl in ((2, '"Opłata za 1 m³"'), (5, '"Abonament"')):
        wu.cell(r, j, "=" + sumifs("q", src='"A – sprzedaż pełna"', gmina=G_PR, usl='"Ścieki"', skl=skl, okres=f"$A{r}")).number_format = NF_Q
        wu.cell(r, j + 1, "=" + sumifs("q", src='"B – 3 wsie (Prószków)"', usl='"Ścieki"', skl=skl, okres=f"$A{r}")).number_format = NF_Q
        wu.cell(r, j + 2, f"={L(j)}{r}-{L(j + 1)}{r}").number_format = NF_Q
    wu.cell(r, 8, f'=IF(AND(D{r}>=-0.001,G{r}>=-0.001),"OK","ujemne – korekta")')
    r += 1
wu.cell(r, 1, "RAZEM").font = f_bold
for j in range(2, 8):
    c = wu.cell(r, j, f"=SUM({L(j)}{r0}:{L(j)}{r - 1})"); c.number_format = NF_Q; c.font = f_bold
wu.cell(r, 8, f'=IF(AND(D{r}>=0,G{r}>=0),"OK","UWAGA")').font = f_bold
r += 3

# 4. porównanie z modelem taryfowym
wu.cell(r, 1, "4. Porównanie z wolumenami 'Wykonanie' w modelu taryfowym ('Taryfy 24.11.2026.xlsx', arkusz 'I Wolumeny ')").font = f_bold
r += 1
wu.cell(r, 1, "Model podaje wykonanie dla 3 lat oznaczonych '1-12', '13-24', '25-36' (data roku przez zewnętrzny link do '1 Terminy' – niedostępny). "
              "Ilości z modelu wpisano ręcznie (niebieskie), jako sumy kolumn danej aglomeracji.").font = f_note
r += 1
hh = ["Pozycja", "Model '1-12'", "Model '13-24'", "Model '25-36'", "PDF VIII 2024 – VII 2025", "PDF VIII 2025 – VII 2026"]
for i, h in enumerate(hh, 1):
    header(wu, r, i, h)
r += 1
MODEL = [  # (opis, (rok1, rok2, rok3), grupa, usluga, skladnik)
    ("Opole – woda m³", (7552141, 7348131, 7201530), T_OP, "Woda", "Opłata za 1 m³"),
    ("Opole – abonament woda szt.", (125490, 123937, 122651), T_OP, "Woda", "Abonament"),
    ("Opole – ścieki m³ (model: z przekroczeniami)", (8709963, 8514347, 8370951), T_OP, "Ścieki", "Opłata za 1 m³"),
    ("Opole – abonament ścieki szt.", (137022, 135052, 132702), T_OP, "Ścieki", "Abonament"),
    ("Turawa – woda m³", (28820, 25770, 25181), T_TU, "Woda", "Opłata za 1 m³"),
    ("Turawa – abonament woda szt.", (782, 783, 785), T_TU, "Woda", "Abonament"),
    ("Turawa – ścieki m³", (27531, 23682, 23618), T_TU, "Ścieki", "Opłata za 1 m³"),
    ("Turawa – abonament ścieki szt.", (770, 771, 773), T_TU, "Ścieki", "Abonament"),
    ("Prószków – ścieki m³", (22354, 21388, 20876), T_PR, "Ścieki", "Opłata za 1 m³"),
    ("Prószków – abonament ścieki szt.", (1143, 1120, 1115), T_PR, "Ścieki", "Abonament"),
    ("Hurt – woda m³", (369621, 299066, 282621), HURT, "Woda", "Opłata za 1 m³"),
    ("Hurt – ścieki m³", (1283599, 635454, 654377), HURT, "Ścieki", "Opłata za 1 m³"),
]
for opis, vals, g, usl, skl in MODEL:
    wu.cell(r, 1, opis)
    for j, v in enumerate(vals, 2):
        c = wu.cell(r, j, v); c.font = f_input; c.number_format = NF_INT
    for j, k in ((5, "VIII 2024 – VII 2025"), (6, "VIII 2025 – VII 2026")):
        wu.cell(r, j, "=" + sumifs("q", kat=f'"{g}"', usl=f'"{usl}"', skl=f'"{skl}"', otar=f'"{k}"')).number_format = NF_INT
    r += 1
wu.cell(r, 1, "Hurt w modelu obejmuje też Chrząstowice i Tarnów Op. – nie w pełni porównywalny z PDF.").font = f_note
for row in wu.iter_rows(min_row=3, max_row=r):
    for c in row:
        if c.value is not None and c.font.name != F:
            c.font = Font(name=F, size=10, bold=c.font.bold, color=c.font.color)

for wsx in wb.worksheets:
    for row in wsx.iter_rows():
        for c in row:
            if c.font.name != F:
                c.font = Font(name=F, size=10, bold=c.font.bold, italic=c.font.italic, color=c.font.color)

wb.save(OUT)
print("zapisano", OUT, "wierszy danych:", len(rows))
