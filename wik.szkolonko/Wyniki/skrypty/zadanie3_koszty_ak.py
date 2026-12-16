"""Zadanie 3: przeniesienie kosztów VIII 2023 – VII 2026 do układu arkusza AK 1-12.

Uruchomienie (z katalogu projektu):
    uv run --with openpyxl python Wyniki/skrypty/zadanie3_koszty_ak.py
"""
import collections
import datetime
from pathlib import Path

import openpyxl
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L

ROOT = Path(__file__).resolve().parents[2]
SRC_COSTS = ROOT / "Koszty VIII 2023 - VII2026" / "Koszty.xlsx"
SRC_MODEL = ROOT / "Taryfy 24.11.2026.xlsx"
OUT = ROOT / "Wyniki" / "Zadanie_3_Koszty_w_ukladzie_AK.xlsx"

HALVES = [  # arkusz źródłowy, rok taryfowy
    ("08-12.2023", "VIII 2023 – VII 2024"),
    ("01-07.2024", "VIII 2023 – VII 2024"),
    ("08-12.2024", "VIII 2024 – VII 2025"),
    ("01-07.2025", "VIII 2024 – VII 2025"),
    ("08-12.2025", "VIII 2025 – VII 2026"),
    ("01-07.2026", "VIII 2025 – VII 2026"),
]
YEARS = ["VIII 2023 – VII 2024", "VIII 2024 – VII 2025", "VIII 2025 – VII 2026"]
YEAR_SHEET = {
    "VIII 2023 – VII 2024": "AK VIII23-VII24",
    "VIII 2024 – VII 2025": "AK VIII24-VII25",
    "VIII 2025 – VII 2026": "AK VIII25-VII26",
}

# Grupy (wiersz nagłówka grupy w AK 1-12 -> zakres wierszy szczegółowych)
GROUPS = [
    ("400", 13, 14, 21),
    ("430", 22, 23, 49),
    ("411", 50, 51, 71),
    ("419", 72, 73, 78),
    ("441-04", 79, 80, 81),
    ("441-05", 82, 83, 90),
    ("440", 91, 92, 120),
    ("usl", 121, 122, 165),
    ("poz", 166, 167, 186),
    ("640", 187, 188, 206),
    ("5xx", 208, 209, 229),
]


# ---------------------------------------------------------------- parsowanie kont
def parse_account(acc):
    """Zwraca (kolumna AK, segment rodzajowy TTTTT, znacznik podatkowy P)."""
    p = acc.split("-")
    syn = p[0]
    if syn in ("501", "502"):  # 501-DD-OO-x-TTTTT-P-...
        return f"{syn}-{p[1]}-{p[2]}", p[4], p[5]
    if syn == "503" and p[1] == "45":
        # 503-45 „Dział Sprzedaży – rozliczenie kanalizacji deszczowej”: model ujmuje w kolumnie 504
        return "504", p[3], p[4]
    if syn == "503":  # 503-DD-OO-TTTTT-P
        return f"{syn}-{p[1]}-{p[2]}", p[3], p[4]
    if syn == "504":  # 504-23-OO-TTTTT-P-...
        return "504", p[3], p[4]
    # 511 / 531 / 551: SSS-DD-TTTTT-P[-...]
    return syn, p[2], p[3]


def group_of(t):
    """Grupa AK dla segmentu, który nie ma własnego wiersza."""
    t3 = t[:3]
    if t3 == "400":
        return "400"
    if t3 == "430":
        return "430"
    if t3 in ("433", "434", "435"):
        return "430"
    if t3 == "411":
        return "411"
    if t3 == "419":
        return "419"
    if t3 == "441" and t[3:5] == "04":
        return "441-04"
    if t3 == "441" and t[3:5] in ("05", "06", "19", "20", "21", "22"):
        return "441-05"
    if t3 in ("440", "441"):
        return "440"
    if t3 in ("426", "427", "429", "432"):
        return "usl"
    if t3 in ("442", "443", "449"):
        return "poz"
    if t3 == "640":
        return "640"
    if t[0] == "5":
        return "5xx"
    return None


# ------------------------------------------------------------- układ AK z modelu
def read_ak_layout():
    wb = openpyxl.load_workbook(SRC_MODEL, read_only=True, data_only=True)
    ws = wb["AK 1-12"]
    rows = {i: r for i, r in enumerate(ws.iter_rows(min_row=1, max_row=235, max_col=50, values_only=True), 1)}
    col_headers = [(c, rows[5][c - 1]) for c in range(5, 50)]  # E..AW
    labels = {i: (rows[i][2], rows[i][3]) for i in range(11, 236)}
    model_vals = {i: {c: rows[i][c - 1] for c in range(5, 50)} for i in range(11, 236)}
    return col_headers, labels, model_vals


def header_key(h):
    h = (h or "").replace("\n", " ")
    for tok in h.split():
        if tok[:3] in ("501", "502", "503") and len(tok) == 9:
            return tok
    if "504" in h:
        return "504"
    for s in ("511", "531", "551"):
        if s in h:
            return s
    if "INWEST" in h.upper():
        return "INW"
    raise ValueError(h)


def row_code_map(labels):
    m = {}
    for i, (c, _) in labels.items():
        if c is None:
            continue
        m.setdefault(str(c).strip(), i)
    return m


# ------------------------------------------------------------------- dane źródłowe
def read_costs():
    wb = openpyxl.load_workbook(SRC_COSTS, read_only=True, data_only=True)
    out = []
    for sheet, year in HALVES:
        for r in list(wb[sheet].iter_rows(values_only=True))[1:]:
            if not r[0]:
                continue
            wn, ma = r[5] or 0, r[6] or 0
            if wn == 0 and ma == 0:
                continue
            base = dict(half=sheet, year=year, acc=r[0], name=r[2] or r[1] or "")
            if r[0].startswith("511") and ma:
                # 511: strona Ma to rozliczenie kosztów usług dodatkowych (na tym samym koncie) – osobno, pamięciowo
                if wn:
                    out.append({**base, "wn": wn, "ma": 0})
                out.append({**base, "wn": 0, "ma": ma, "roz511": True})
                continue
            out.append({**base, "wn": wn, "ma": ma})
    return out


# -------------------------------------------------------------------- mapowanie
def classify(t, pp, codes):
    """Zwraca (rodzaj, klucz wiersza, opis).

    rodzaj: 'ak' – istniejący wiersz AK, 'add' – wiersz dodany w grupie,
            'roz' – rozliczenie kosztów (00000–00004), 'r551' – rozliczenie 551 na koszt własny.
    """
    if t in ("00000", "00001", "00002", "00003", "00004"):
        return "roz", t, None
    if t[0] == "7":
        return "r551", t, None
    if t == "44310":
        return "ak", 176, None
    if t[:3] == "443":
        return "ak", 177, None
    if t[:3] == "640":
        code = f"640-{t[3:]}"
        if code in codes:
            return "ak", codes[code], None
        return "add", ("640", code), None
    if t[0] == "5":
        if t in codes:
            return "ak", codes[t], None
        return "add", ("5xx", t), None
    code = f"{t[:3]}-{t[3:]}-{pp}"
    if code in codes:
        return "ak", codes[code], None
    # brak wiersza z tym znacznikiem podatkowym -> wiersz tego samego konta z innym znacznikiem (jak w modelu)
    for alt in ("1", "2", "0", "3"):
        ac = f"{t[:3]}-{t[3:]}-{alt}"
        if ac in codes:
            return "ak", codes[ac], f"przypisano do wiersza {ac} (brak wiersza ze znacznikiem {pp})"
    return "add", (group_of(t), code), None


def main():
    col_headers, labels, model_vals = read_ak_layout()
    codes = row_code_map(labels)
    codes_int = {str(k): v for k, v in codes.items()}
    codes = {**codes, **codes_int}

    data = read_costs()

    # kolumny: układ AK + kolumny dodane dla kont spoza układu
    ak_cols = [(header_key(h), h) for _, h in col_headers]
    ak_keys = [k for k, _ in ak_cols]
    seg_names = {}
    for d in data:
        col, t, pp = parse_account(d["acc"])
        d["col"], d["t"], d["pp"] = col, t, pp
        seg_names.setdefault((t, pp), d["name"])
    extra_cols = sorted({d["col"] for d in data} - set(ak_keys))
    cols = []
    for k, h in ak_cols:
        # kolumny dodane wstawiamy przed kolumną 504
        if k == "504":
            for e in extra_cols:
                cols.append((e, f"{e}\n(konto spoza układu AK)", True))
        cols.append((k, h, False))

    # klasyfikacja
    added_rows = collections.defaultdict(dict)  # grupa -> code -> label
    for d in data:
        if d.get("roz511"):
            kind, key, note = "roz", "511Ma", "strona Ma konta 511 – rozliczenie usług dodatkowych"
        else:
            kind, key, note = classify(d["t"], d["pp"], codes)
        d["kind"], d["key"], d["note"] = kind, key, note
        if kind == "add":
            g, code = key
            nm = d["name"]
            # obetnij przedrostek z nazwą działu
            added_rows[g].setdefault(code, nm)

    # agregaty
    agg = collections.defaultdict(float)  # (year, rowkey, col) -> wartość
    agg_half = collections.defaultdict(float)
    for d in data:
        v = d["wn"] - d["ma"]
        rk = d["key"] if d["kind"] == "ak" else (d["kind"], d["key"] if d["kind"] != "add" else d["key"][1])
        d["rk"] = rk
        agg[(d["year"], rk, d["col"])] += v
        agg_half[(d["half"], rk, d["col"])] += v

    # ------------------------------------------------------------ zeszyt wynikowy
    wb = openpyxl.Workbook()
    wb.remove(wb.active)

    thin = Side(style="thin", color="BFBFBF")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    f_head = PatternFill("solid", fgColor="1F4E78")
    f_grp = PatternFill("solid", fgColor="DDEBF7")
    f_tot = PatternFill("solid", fgColor="BDD7EE")
    f_add = PatternFill("solid", fgColor="FFF2CC")
    f_memo = PatternFill("solid", fgColor="EDEDED")
    num = '#,##0.00;[Red]-#,##0.00;"–"'
    white_b = Font(bold=True, color="FFFFFF")
    bold = Font(bold=True)

    # opis kolumn segmentu (nazwy) dla wierszy dodanych
    seg_label = {}
    for d in data:
        if d["kind"] == "add":
            code = d["key"][1]
            nm = d["name"]
            # usuń nazwę jednostki: bierzemy fragment od pierwszego słowa pisanego małą literą po nazwie działu
            seg_label.setdefault(code, set()).add(nm)

    fixed_labels = {
        "50345": "Dział Sprzedaży – rozliczenie kanalizacji deszczowej (503-45)",
        "53158": "Dział Inwestycji – Biuro Projektów",
    }

    def short_label(code):
        if code in fixed_labels:
            return fixed_labels[code]
        names = {n for n in seg_label.get(code, {""}) if n}
        strip = ("Koszty ogólnozakładowe ", "Dział Produkcji Wody Opole ")
        names = {next((n[len(x):] for x in strip if n.startswith(x)), n) for n in names} or {""}
        # wspólny sufiks nazw z różnych działów = nazwa segmentu
        names = list(names)
        if len(names) == 1:
            return names[0]
        rev = [n[::-1] for n in names]
        pref = []
        for chars in zip(*rev):
            if len(set(chars)) == 1:
                pref.append(chars[0])
            else:
                break
        s = "".join(pref)[::-1].strip()
        return s if len(s) > 8 else names[0]

    # struktura wierszy: lista (typ, ...) w kolejności arkusza
    def build_row_plan():
        plan = []  # (rodzaj, klucz, kod, opis)
        g_by_head = {h: (g, a, b) for g, h, a, b in GROUPS}
        r = 11
        while r <= 235:
            c, lab = labels[r]
            if r in g_by_head:
                g, a, b = g_by_head[r]
                plan.append(("grp", r, c, lab, g))
                for rr in range(a, b + 1):
                    plan.append(("det", rr, labels[rr][0], labels[rr][1]))
                for code in sorted(added_rows.get(g, {})):
                    plan.append(("add", code, code, short_label(code)))
                plan.append(("grpend", g))
                r = b + 1
                continue
            if r in (11, 12, 207, 235):
                plan.append(("sum", r, c, lab))
            elif r == 230:
                plan.append(("det", r, c, lab))
            elif r in (231, 232, 233, 234):
                plan.append(("adj", r, c, lab))
            elif c is not None or lab:
                plan.append(("txt", r, c, lab))
            r += 1
        return plan

    plan = build_row_plan()

    def write_ak_sheet(ws, title, getter, compare=None):
        ncol = len(cols)
        first_c, last_c = 5, 4 + ncol
        sum_c, inw_idx = last_c + 1, None
        ws["C2"] = "Zestawienie kosztów w układzie arkusza AK 1-12 (zał. 3a) modelu taryfowego"
        ws["C2"].font = Font(bold=True, size=13)
        ws["C3"] = f"Okres: {title}.  Źródło: Koszty VIII 2023 - VII2026/Koszty.xlsx (obroty Wn − Ma)."
        ws["C3"].font = Font(italic=True)
        hr = 5
        for c in range(3, sum_c + 1):
            ws.cell(hr, c).fill = f_head
        ws.cell(hr, 3, "L.p. / konto").font = white_b
        ws.cell(hr, 4, "Wyszczególnienie").font = white_b
        for j, (k, h, extra) in enumerate(cols):
            cell = ws.cell(hr, first_c + j, h)
            cell.font = white_b
            if extra:
                cell.fill = PatternFill("solid", fgColor="BF8F00")
        ws.cell(hr, sum_c, "Suma").font = white_b
        for c in range(3, sum_c + 1):
            ws.cell(hr, c).alignment = Alignment(wrap_text=True, horizontal="center", vertical="center")
            ws.cell(hr, c).border = border
        ws.row_dimensions[hr].height = 62
        ws.column_dimensions["A"].width = 2
        ws.column_dimensions["B"].width = 2
        ws.column_dimensions["C"].width = 11
        ws.column_dimensions["D"].width = 58
        for c in range(first_c, sum_c + 1):
            ws.column_dimensions[L(c)].width = 14
        ws.freeze_panes = ws.cell(hr + 1, first_c)

        r = hr + 1
        pos = {}  # klucz AK -> wiersz w arkuszu
        grp_rows = {}
        grp_start = None
        for item in plan:
            kind = item[0]
            if kind == "grp":
                _, akr, c, lab, g = item
                pos[akr] = r
                grp_rows[g] = [r, None, None]
                ws.cell(r, 3, c)
                ws.cell(r, 4, lab)
                for cc in range(3, sum_c + 1):
                    ws.cell(r, cc).fill = f_grp
                    ws.cell(r, cc).font = bold
                grp_start = r + 1
                r += 1
            elif kind == "grpend":
                g = item[1]
                hrw = grp_rows[g][0]
                for cc in range(first_c, sum_c + 1):
                    if cc == sum_c:
                        ws.cell(hrw, cc, f"=SUM({L(first_c)}{hrw}:{L(last_c)}{hrw})")
                    else:
                        ws.cell(hrw, cc, f"=SUM({L(cc)}{grp_start}:{L(cc)}{r - 1})")
            elif kind in ("det", "add"):
                key = item[1] if kind == "det" else ("add", item[1])
                if kind == "det":
                    pos[item[1]] = r
                ws.cell(r, 3, item[2])
                ws.cell(r, 4, item[3])
                for j, (k, h, extra) in enumerate(cols):
                    v = getter(key, k)
                    if abs(v) > 0.004:
                        ws.cell(r, first_c + j, round(v, 2))
                ws.cell(r, sum_c, f"=SUM({L(first_c)}{r}:{L(last_c)}{r})")
                if kind == "add":
                    for cc in range(3, sum_c + 1):
                        ws.cell(r, cc).fill = f_add
                    ws.cell(r, 3).comment = Comment(
                        "Segment konta występujący w księgach, dla którego w AK 1-12 nie ma wiersza – dodany w tej grupie.",
                        "Analiza",
                    )
                r += 1
            elif kind in ("sum", "adj", "txt"):
                akr = item[1]
                pos[akr] = r
                ws.cell(r, 3, item[2])
                ws.cell(r, 4, item[3])
                if kind == "adj":
                    ws.cell(r, 4).comment = Comment(
                        "Korekta taryfowa – w modelu wprowadzana ręcznie; nie wynika z ksiąg. Do uzupełnienia przy przenoszeniu do modelu.",
                        "Analiza",
                    )
                r += 1

        # formuły sum
        def rr(akr):
            return pos[akr]

        groups_a = [13, 22, 50, 72, 79, 82, 91, 121, 166, 187]
        for cc in range(first_c, sum_c + 1):
            C = L(cc)
            if cc == sum_c:
                for akr in (11, 12, 207, 208, 235):
                    ws.cell(rr(akr), cc, f"=SUM({L(first_c)}{rr(akr)}:{L(last_c)}{rr(akr)})")
                continue
            ws.cell(rr(12), cc, "=" + "+".join(f"{C}{rr(g)}" for g in groups_a))
            ws.cell(rr(207), cc, f"={C}{rr(208)}+{C}{rr(230)}")
            ws.cell(rr(11), cc, f"={C}{rr(12)}+{C}{rr(207)}")
            ws.cell(rr(235), cc, f"={C}{rr(11)}+{C}{rr(231)}+{C}{rr(232)}+{C}{rr(233)}+{C}{rr(234)}")
        for akr in (11, 12, 207, 235):
            for cc in range(3, sum_c + 1):
                ws.cell(rr(akr), cc).fill = f_tot
                ws.cell(rr(akr), cc).font = bold
        for cc in range(3, sum_c + 1):
            ws.cell(rr(208), cc).font = bold
            ws.cell(rr(208), cc).fill = f_grp

        last_ak = r - 1
        # ---- pozycje pamięciowe
        r += 1
        ws.cell(r, 3, "Pozycje pamięciowe – poza układem AK (nie wchodzą do sumy kosztów)").font = Font(bold=True, size=12)
        r += 1
        memo_start = r
        memo = [("roz", t, f"Rozliczenia kosztowe – segment {t}") for t in ("00000", "00001", "00002", "00003", "00004")]
        memo += [("roz", "511Ma", "Rozliczenie kosztów usług dodatkowych (obroty Ma kont 511)")]
        r551 = {
            "72101": "Koszt własny produkcji wody (PW)",
            "72111": "Koszt własny sieci wodociągowej (SW)",
            "72143": "Koszt własny – abonament woda",
            "72221": "Koszt własny sieci kanalizacyjnej (SK)",
            "72231": "Koszt własny oczyszczalni ścieków (OŚ)",
            "72243": "Koszt własny – abonament kanalizacja",
            "72300": "Koszt własny usług odpłatnych",
            "72423": "Koszt własny kanalizacji deszczowej",
            "76109": "Koszt własny wynajmowanych obiektów",
        }
        memo += [("r551", t, f"551 → {t} {lab}") for t, lab in r551.items()]
        for kind, t, lab in memo:
            vals = [getter((kind, t), k) for k, _, _ in cols]
            if all(abs(v) < 0.005 for v in vals):
                continue
            ws.cell(r, 3, t)
            ws.cell(r, 4, lab)
            for j, v in enumerate(vals):
                if abs(v) > 0.004:
                    ws.cell(r, first_c + j, round(v, 2))
            ws.cell(r, sum_c, f"=SUM({L(first_c)}{r}:{L(last_c)}{r})")
            for cc in range(3, sum_c + 1):
                ws.cell(r, cc).fill = f_memo
            r += 1
        memo_end = r - 1
        r += 1
        ws.cell(r, 4, "Kontrola: koszty (wiersz 1) + pozycje pamięciowe = saldo obrotów kont 5xx").font = bold
        for cc in range(first_c, sum_c + 1):
            C = L(cc)
            ws.cell(r, cc, f"={C}{rr(11)}+SUM({C}{memo_start}:{C}{memo_end})")
            ws.cell(r, cc).font = bold
        ctrl_row = r
        r += 1
        ws.cell(r, 4, "Saldo obrotów kont wg ksiąg (Wn − Ma)")
        for j, (k, _, _) in enumerate(cols):
            ws.cell(r, first_c + j, round(getter(("all",), k), 2))
        ws.cell(r, sum_c, f"=SUM({L(first_c)}{r}:{L(last_c)}{r})")
        r += 1
        ws.cell(r, 4, "Różnica (powinna wynosić 0)").font = bold
        for cc in range(first_c, sum_c + 1):
            ws.cell(r, cc, f"=ROUND({L(cc)}{ctrl_row}-{L(cc)}{r - 1},2)")
            ws.cell(r, cc).font = Font(bold=True, color="C00000")

        for row in ws.iter_rows(min_row=hr + 1, max_row=r, min_col=3, max_col=sum_c):
            for cell in row:
                cell.border = border
                if cell.column >= first_c:
                    cell.number_format = num
                if cell.column == 4:
                    cell.alignment = Alignment(wrap_text=False)
        return pos

    # gettery
    totals_by_col = collections.defaultdict(float)
    for d in data:
        totals_by_col[(d["year"], d["col"])] += d["wn"] - d["ma"]
        totals_by_col[(d["half"], d["col"])] += d["wn"] - d["ma"]

    def mk_getter(period, src):
        def g(key, col):
            if key == ("all",):
                return totals_by_col[(period, col)]
            if isinstance(key, tuple) and key[0] == "add":
                return src[(period, ("add", key[1]), col)]
            if isinstance(key, tuple):
                return src[(period, key, col)]
            return src[(period, key, col)]

        return g

    # klucze 'add' w agg: rk=('add', code)
    # ---- arkusz opisu
    ws0 = wb.create_sheet("Opis")

    positions = {}
    for y in YEARS:
        ws = wb.create_sheet(YEAR_SHEET[y])
        positions[y] = write_ak_sheet(ws, y, mk_getter(y, agg))

    # ---- porównanie lat (suma wszystkich działalności)
    wsP = wb.create_sheet("Porównanie lat")
    wsP["C2"] = "Koszty wg pozycji AK – porównanie trzech lat taryfowych (kolumna „Suma”)"
    wsP["C2"].font = Font(bold=True, size=13)
    ref = wb[YEAR_SHEET[YEARS[0]]]
    sum_col = 4 + len(cols) + 1
    heads = ["L.p. / konto", "Wyszczególnienie"] + YEARS + ["Zmiana r/r 2 (%)", "Zmiana r/r 3 (%)"]
    for j, h in enumerate(heads):
        c = wsP.cell(4, 3 + j, h)
        c.font = white_b
        c.fill = f_head
        c.alignment = Alignment(wrap_text=True, horizontal="center")
    wsP.column_dimensions["C"].width = 11
    wsP.column_dimensions["D"].width = 58
    for c in "EFGHI":
        wsP.column_dimensions[c].width = 17
    r = 5
    for row in range(6, ref.max_row + 1):
        lab = ref.cell(row, 4).value
        if lab is None:
            continue
        wsP.cell(r, 3, f"='{ref.title}'!C{row}")
        wsP.cell(r, 4, f"='{ref.title}'!D{row}")
        for j, y in enumerate(YEARS):
            wsP.cell(r, 5 + j, f"='{YEAR_SHEET[y]}'!{L(sum_col)}{row}")
            wsP.cell(r, 5 + j).number_format = num
        wsP.cell(r, 8, f'=IFERROR(F{r}/E{r}-1,"")')
        wsP.cell(r, 9, f'=IFERROR(G{r}/F{r}-1,"")')
        wsP.cell(r, 8).number_format = "0.0%"
        wsP.cell(r, 9).number_format = "0.0%"
        src_fill = ref.cell(row, 3).fill
        if src_fill and src_fill.fgColor and src_fill.fgColor.rgb not in (None, "00000000"):
            for cc in range(3, 10):
                wsP.cell(r, cc).fill = PatternFill("solid", fgColor=src_fill.fgColor.rgb)
        if ref.cell(row, 3).font.bold:
            for cc in range(3, 10):
                wsP.cell(r, cc).font = bold
        r += 1
    wsP.freeze_panes = "E5"

    # ---- uzgodnienie z modelem (VIII 2025 – VII 2026)
    wsU = wb.create_sheet("Uzgodnienie z modelem")
    y = YEARS[2]
    g = mk_getter(y, agg)
    detail_rows = [rr for _, _, a, b in GROUPS for rr in range(a, b + 1)] + [230]
    col_idx = {k: 5 + i for i, (k, _) in enumerate(ak_cols)}
    diffs = []
    col_tot = collections.defaultdict(lambda: [0.0, 0.0])
    for akr in detail_rows:
        for k, h in ak_cols:
            mv = model_vals[akr][col_idx[k]]
            mv = mv if isinstance(mv, (int, float)) else 0.0
            ov = g(akr, k) if k != "INW" else 0.0
            col_tot[k][0] += mv
            col_tot[k][1] += ov
            if abs(mv - ov) > 0.01:
                diffs.append((akr, labels[akr][0], labels[akr][1], k, mv, ov, ov - mv))
    # koszty spoza układu AK (wiersze dodane) – też do uzgodnienia
    added_by_col = collections.defaultdict(float)
    for (yy, rk, col), v in agg.items():
        if yy == y and isinstance(rk, tuple) and rk[0] == "add":
            added_by_col[col] += v

    wsU["B2"] = "Uzgodnienie: model taryfowy (AK 1-12, VIII 2025 – VII 2026) vs. dane księgowe z Koszty.xlsx"
    wsU["B2"].font = Font(bold=True, size=13)
    wsU["B3"] = (
        "Porównanie dotyczy wierszy szczegółowych (bez sum). Wartość „Księgi” = obroty Wn − Ma za 08-12.2025 + 01-07.2026."
    )
    hdr = ["Kolumna AK", "Model AK 1-12", "Księgi – wiersze AK", "Różnica", "Księgi – wiersze spoza AK", "Różnica łącznie"]
    for j, h in enumerate(hdr):
        c = wsU.cell(5, 2 + j, h)
        c.font = white_b
        c.fill = f_head
        c.alignment = Alignment(wrap_text=True, horizontal="center")
    r = 6
    for k, h in ak_cols:
        mv, ov = col_tot[k]
        ad = added_by_col.get(k, 0.0)
        wsU.cell(r, 2, h.replace("\n", " "))
        wsU.cell(r, 3, round(mv, 2))
        wsU.cell(r, 4, round(ov, 2))
        wsU.cell(r, 5, f"=D{r}-C{r}")
        wsU.cell(r, 6, round(ad, 2))
        wsU.cell(r, 7, f"=E{r}+F{r}")
        r += 1
    for e in extra_cols:
        wsU.cell(r, 2, f"{e} (konto spoza układu AK)")
        wsU.cell(r, 3, 0)
        wsU.cell(r, 4, 0)
        wsU.cell(r, 5, f"=D{r}-C{r}")
        mapped = sum(
            v
            for (yy, rk, col), v in agg.items()
            if yy == y and col == e and not (isinstance(rk, tuple) and rk[0] in ("roz", "r551"))
        )
        wsU.cell(r, 6, round(mapped, 2))
        wsU.cell(r, 7, f"=E{r}+F{r}")
        for cc in range(2, 8):
            wsU.cell(r, cc).fill = f_add
        r += 1
    wsU.cell(r, 2, "RAZEM").font = bold
    for cc in range(3, 8):
        wsU.cell(r, cc, f"=SUM({L(cc)}6:{L(cc)}{r - 1})").font = bold
    tot_row = r
    for row in wsU.iter_rows(min_row=6, max_row=r, min_col=3, max_col=7):
        for c in row:
            c.number_format = num
    wsU.column_dimensions["B"].width = 34
    for c in "CDEFG":
        wsU.column_dimensions[c].width = 18

    r += 2
    wsU.cell(r, 2, f"Różnice w poszczególnych komórkach (|różnica| > 0,01 zł): {len(diffs)} pozycji").font = Font(
        bold=True, size=12
    )
    r += 1
    hdr2 = ["Wiersz AK (nr)", "Kod", "Pozycja", "Kolumna", "Model", "Księgi", "Różnica (księgi − model)"]
    for j, h in enumerate(hdr2):
        c = wsU.cell(r, 2 + j, h)
        c.font = white_b
        c.fill = f_head
    r += 1
    for akr, code, lab, k, mv, ov, df in sorted(diffs, key=lambda x: -abs(x[6])):
        wsU.cell(r, 2, akr)
        wsU.cell(r, 3, code)
        wsU.cell(r, 4, lab)
        wsU.cell(r, 5, k)
        wsU.cell(r, 6, round(mv, 2)).number_format = num
        wsU.cell(r, 7, round(ov, 2)).number_format = num
        wsU.cell(r, 8, round(df, 2)).number_format = num
        r += 1
    wsU.freeze_panes = "C6"

    # ---- dane szczegółowe
    wsD = wb.create_sheet("Dane źródłowe")
    hdr3 = [
        "Półrocze (arkusz)",
        "Rok taryfowy",
        "Konto",
        "Nazwa konta",
        "Obroty Wn",
        "Obroty Ma",
        "Koszt (Wn − Ma)",
        "Kolumna AK",
        "Segment",
        "Znacznik (P)",
        "Kod wiersza AK",
        "Wiersz AK 1-12 (nr)",
        "Klasyfikacja",
        "Uwagi",
    ]
    for j, h in enumerate(hdr3):
        c = wsD.cell(1, 1 + j, h)
        c.font = white_b
        c.fill = f_head
    kind_lab = {
        "ak": "wiersz AK",
        "add": "wiersz dodany (brak w AK)",
        "roz": "rozliczenie kosztów (pamięciowo)",
        "r551": "rozliczenie 551 na koszt własny (pamięciowo)",
    }
    for i, d in enumerate(data, 2):
        if d["kind"] == "ak":
            code, akrow = labels[d["key"]][0], d["key"]
        elif d["kind"] == "add":
            code, akrow = d["key"][1], None
        else:
            code, akrow = d["key"], None
        vals = [
            d["half"],
            d["year"],
            d["acc"],
            d["name"],
            d["wn"],
            d["ma"],
            round(d["wn"] - d["ma"], 2),
            d["col"],
            d["t"],
            d["pp"],
            str(code),
            akrow,
            kind_lab[d["kind"]],
            d.get("note") or ("kolumna 504 – jak w modelu (503-45 rozliczenie kanalizacji deszczowej)" if d["acc"].startswith("503-45") else None),
        ]
        for j, v in enumerate(vals):
            wsD.cell(i, 1 + j, v)
        for j in (5, 6, 7):
            wsD.cell(i, j).number_format = "#,##0.00"
    wsD.auto_filter.ref = f"A1:N{len(data) + 1}"
    wsD.freeze_panes = "A2"
    for j, w in enumerate([12, 20, 32, 70, 14, 14, 14, 12, 9, 9, 12, 10, 34, 50], 1):
        wsD.column_dimensions[L(j)].width = w

    # ---- kontrola półroczy
    wsK = wb.create_sheet("Kontrola półroczy")
    wsK["B2"] = "Kontrola kompletności: obroty kont 5xx w każdym półroczu"
    wsK["B2"].font = Font(bold=True, size=13)
    hdr4 = ["Półrocze", "Rok taryfowy", "Koszty w układzie AK", "w tym wiersze dodane", "Rozliczenia (00000–00004)", "Rozliczenie 551 (72x/76x)", "Razem", "Saldo obrotów wg ksiąg", "Różnica"]
    for j, h in enumerate(hdr4):
        c = wsK.cell(4, 2 + j, h)
        c.font = white_b
        c.fill = f_head
        c.alignment = Alignment(wrap_text=True, horizontal="center")
    r = 5
    for half, year in HALVES:
        s = collections.Counter()
        for d in data:
            if d["half"] != half:
                continue
            v = d["wn"] - d["ma"]
            s[d["kind"]] += v
            s["all"] += v
        wsK.cell(r, 2, half)
        wsK.cell(r, 3, year)
        wsK.cell(r, 4, round(s["ak"] + s["add"], 2))
        wsK.cell(r, 5, round(s["add"], 2))
        wsK.cell(r, 6, round(s["roz"], 2))
        wsK.cell(r, 7, round(s["r551"], 2))
        wsK.cell(r, 8, f"=D{r}+F{r}+G{r}")
        wsK.cell(r, 9, round(s["all"], 2))
        wsK.cell(r, 10, f"=ROUND(H{r}-I{r},2)")
        for cc in range(4, 11):
            wsK.cell(r, cc).number_format = num
        r += 1
    wsK.column_dimensions["B"].width = 12
    wsK.column_dimensions["C"].width = 22
    for c in "DEFGHIJ":
        wsK.column_dimensions[c].width = 18

    # ---- słownik wierszy dodanych
    wsS = wb.create_sheet("Wiersze dodane")
    wsS["B2"] = "Segmenty kont z ksiąg, dla których w AK 1-12 nie ma wiersza (dodane w odpowiedniej grupie)"
    wsS["B2"].font = Font(bold=True, size=13)
    for j, h in enumerate(["Grupa AK", "Kod", "Nazwa"] + YEARS):
        c = wsS.cell(4, 2 + j, h)
        c.font = white_b
        c.fill = f_head
    gname = {"400": "400 Amortyzacja", "430": "430 Wynagrodzenia z narzutami", "411": "411 Materiały", "419": "419 Energia",
             "441-04": "441-04 Opłaty za korzystanie ze środowiska", "441-05": "441-05 Opłaty za usługi wodne",
             "440": "440 Podatki i opłaty inne", "usl": "426; 427; 429 Usługi obce", "poz": "442; 443; 449 Pozostałe koszty",
             "640": "640 Rozliczenia międzyokresowe", "5xx": "501–531 Rozliczenie kosztów wydziałowych"}
    r = 5
    for gk, _, _, _ in GROUPS:
        for code in sorted(added_rows.get(gk, {})):
            wsS.cell(r, 2, gname[gk])
            wsS.cell(r, 3, code)
            wsS.cell(r, 4, short_label(code))
            for j, yy in enumerate(YEARS):
                v = sum(val for (y2, rk, col), val in agg.items() if y2 == yy and rk == ("add", code))
                wsS.cell(r, 5 + j, round(v, 2)).number_format = num
            r += 1
    wsS.column_dimensions["B"].width = 40
    wsS.column_dimensions["C"].width = 12
    wsS.column_dimensions["D"].width = 80
    for c in "EFG":
        wsS.column_dimensions[c].width = 18

    # ---- Opis
    n_add = sum(len(v) for v in added_rows.values())
    lines = [
        ("Zadanie 3 – Koszty VIII 2023 – VII 2026 w układzie arkuszy AK modelu taryfowego", "h1"),
        (f"Wygenerowano: {datetime.date.today():%d.%m.%Y}. Źródła: „Koszty VIII 2023 - VII2026/Koszty.xlsx” (obroty kont) i „Taryfy 24.11.2026.xlsx” (układ arkusza AK 1-12).", ""),
        ("", ""),
        ("Zawartość pliku", "h2"),
        ("• AK VIII23-VII24, AK VIII24-VII25, AK VIII25-VII26 – koszty roku taryfowego w układzie AK 1-12 (te same wiersze, kolumny i sumy co w modelu).", ""),
        ("• Porównanie lat – kolumna „Suma” z trzech arkuszy AK obok siebie, ze zmianą r/r.", ""),
        ("• Uzgodnienie z modelem – porównanie arkusza AK VIII25-VII26 z wartościami wpisanymi w modelu (AK 1-12), po kolumnach i po komórkach.", ""),
        ("• Dane źródłowe – każde konto z obrotami, z przypisaną kolumną i wierszem AK (do filtrowania i weryfikacji).", ""),
        ("• Kontrola półroczy – kompletność przeniesienia dla każdego z 6 arkuszy źródłowych.", ""),
        ("• Wiersze dodane – segmenty kont, których nie ma w AK 1-12.", ""),
        ("", ""),
        ("Zasady przypisania", "h2"),
        ("1. Rok taryfowy = arkusz 08-12 roku n + arkusz 01-07 roku n+1. Wartość = Obroty Wn − Obroty Ma za półrocze (nie wartości narastające).", ""),
        ("2. Kolumna: dla 501/502/503 – konto syntetyczne-działalność-obszar (np. 501-01-01 PW Opole); 504 – jedna kolumna Kanalizacja deszczowa; 511, 531, 551 – po jednej kolumnie, jak w modelu.", ""),
        ("3. Wiersz: segment rodzajowy konta + znacznik podatkowy, np. 501-01-01-0-40001-1-… → wiersz 400-01-1. Konta 640xx → wiersz 640-xx (bez rozróżnienia znacznika). Segmenty 5xxxx (np. 53151) → wiersze „Rozliczenie kosztów wydziałowych”.", ""),
        ("4. Konto 443 (reprezentacja i reklama): 44310 (sponsoring) → wiersz „sponsoring”; pozostałe 443xx → wiersz „pozostałe koszty”. W modelu część tych kosztów (203 005,13 zł w VIII 2025 – VII 2026) przeniesiono ręcznie do wiersza „edukacja odbiorców”. Tego podziału nie da się odtworzyć z planu kont, dlatego wiersz „edukacja” pozostaje pusty. Do decyzji WiK, które podkonta 443 uznać za edukację.", ""),
        ("5. Gdy w AK nie ma wiersza z danym znacznikiem podatkowym (np. 433-01-2), koszt trafia do wiersza tego samego konta z innym znacznikiem (np. 433-01-1), tak jak w modelu. Informacja jest w kolumnie „Uwagi” arkusza „Dane źródłowe”.", ""),
        (f"6. Segmenty, których w AK 1-12 nie ma wcale ({n_add} kodów), dodano na końcu właściwej grupy (żółte tło). Wchodzą do sum grup.", ""),
        ("7. Konto 503-45-01 (Dział Sprzedaży – rozliczenie kanalizacji deszczowej) ujęto w kolumnie 504, tak jak w modelu. Konto 511: koszt = obroty Wn; obroty Ma tych samych kont to rozliczenie usług dodatkowych, pokazane pamięciowo (w modelu również ujęto obroty Wn).", ""),
        ("8. Pozycje pamięciowe pod tabelą (nie wchodzą do kosztów): rozliczenia kosztowe 00000–00004 (przeksięgowania z kont 5xx) oraz rozliczenie kosztów ogólnozakładowych 551 na koszt własny (72101 … 76109), w tym osobne pule abonamentowe 72143 i 72243.", ""),
        ("9. Korekty taryfowe (wiersze 2–5: odjęcie reklamy, hydrantów itp.) oraz ręczne przeksięgowania z modelu (np. 640-08 / 640-27 – waloryzacja wynagrodzeń, rezerwa na energię) nie są danymi księgowymi i nie zostały przeniesione.", ""),
        ("", ""),
        ("Kontrola", "h2"),
        ("• W każdym arkuszu AK pod tabelą: koszty + pozycje pamięciowe = saldo obrotów kont 5xx (wiersz „Różnica” = 0).", ""),
        ("• Arkusz „Kontrola półroczy”: kompletność dla każdego półrocza.", ""),
        ("• Arkusz „Uzgodnienie z modelem”: różnice między księgami a wartościami w modelu za VIII 2025 – VII 2026.", ""),
        ("", ""),
        ("Wyniki uzgodnienia z modelem (VIII 2025 – VII 2026)", "h2"),
        ("Koszty wg ksiąg w układzie AK (wiersz 1, kolumna „Suma”): 166 858 243,85 zł; w modelu (AK 1-12): 166 547 063,40 zł. Różnica: +311 180,45 zł (księgi wyżej). Poza trzema kolumnami (504, 502-31-51, 511) sumy wszystkich kolumn zgadzają się z modelem co do grosza.", ""),
        ("A. Różnice zmieniające sumę kolumny – do wyjaśnienia z WiK:", "b"),
        ("   • 504 Kanalizacja deszczowa: rozliczenia z działów 50231 OŚ (+175 061,92), 50221 SK (+62 113,34), 50232 Suszarnia (+32 181,02) – razem +269 356,28 zł więcej w księgach niż w modelu. Możliwe, że model przygotowano przed ostatnimi przeksięgowaniami za VII 2026.", ""),
        ("   • 502-31-51 OŚ Kosorowice – Tarnów Opolski, 411-01-1 Materiały: +41 679,36 zł w księgach.", ""),
        ("   • 511 Usługi dodatkowe, 50221: +144,79 zł (oraz 0,02 zł zaokrąglenia w 50111).", ""),
        ("B. Ręczne przeksięgowania w modelu – bez wpływu na sumę kolumny (w tym pliku pokazano dane z ksiąg):", "b"),
        ("   • 640-08 ↔ 640-27 (waloryzacja wynagrodzeń / rezerwa na koszty bieżące) w kolumnach 501-01-01, 501-11-01, 502-21-01, 502-31-01, 531 i 551.", ""),
        ("   • 443: 203 005,13 zł przeniesione w modelu z „pozostałe koszty” do „edukacja odbiorców” (kolumna 551).", ""),
        ("   • 502-21-01: 628 471,33 zł z 427-01-1 wykazane w wierszu 427-01-0, a 5 000 zł z 429-99-1 przeniesione do 427.", ""),
        ("   • 504: rozliczenie 50345 (Dział Sprzedaży – kanalizacja deszczowa, 21 932,86 zł) wykazane w modelu w wierszu 50344 BOK.", ""),
        ("   • 551: 429-32-2 (Cyberbezpieczny – usługi wspomagające, 5 600 zł) wykazane w modelu w 429-31-2.", ""),
        ("   • 503-43-01: 81,48 zł z 441-12-1 (VAT niepodlegający zwrotowi) wykazane w modelu jako 442-01-1 (podróże służbowe) – prawdopodobnie pomyłka.", ""),
        ("C. Uwaga metodyczna: kolumna „Suma” w AK (tak jak w modelu) liczy koszty działalności pomocniczej (531) i rozliczenia 5xx-5xx dwukrotnie – raz w kolumnie 531/503-45, raz w działalności, która je otrzymała. Suma nie jest więc kosztem całej spółki.", ""),
    ]
    for i, (t, st) in enumerate(lines, 2):
        c = ws0.cell(i, 2, t)
        if st == "h1":
            c.font = Font(bold=True, size=14)
        elif st == "h2":
            c.font = Font(bold=True, size=12, color="1F4E78")
        elif st == "b":
            c.font = bold
        c.alignment = Alignment(wrap_text=True, vertical="top")
    ws0.column_dimensions["B"].width = 140

    OUT.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT)
    print("Zapisano:", OUT)
    print("Kolumny dodane:", extra_cols)
    print("Wiersze dodane:", n_add)
    print("Różnice komórkowe vs model:", len(diffs))


if __name__ == "__main__":
    main()
