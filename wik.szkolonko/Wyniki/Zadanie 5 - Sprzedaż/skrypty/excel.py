"""Buduje skoroszyt z zestawieniem sprzedaży (zadanie 5)."""
import json, sys, datetime
from collections import defaultdict
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as gl

SCR = sys.argv[1]
OUT = sys.argv[2]
ALL = json.load(open(f'{SCR}/all.json'))
MODEL = json.load(open(f'{SCR}/model.json'))

YEARS = ['VIII 2023 - VII 2024', 'VIII 2024 - VII 2025', 'VIII 2025 - VII 2026']
EXTRA = 'VIII-X 2026 (poza zakresem)'
TARYFY = ['Opole', 'Turawa', 'Prószków']
KAT = ['Indywidualni', 'Uspołecznieni', 'Przemysłowi', 'Brak grupy']
MIES = ['styczeń', 'luty', 'marzec', 'kwiecień', 'maj', 'czerwiec', 'lipiec', 'sierpień', 'wrzesień', 'październik', 'listopad', 'grudzień']
# okres rozliczeniowy (mies.) wg arkusza 'I Wolumeny' modelu taryfowego (wiersze 7 i 57)
OKRES = {('Opole', 'Indywidualni'): 2, ('Turawa', 'Indywidualni'): 2, ('Prószków', 'Indywidualni'): 3,
         ('Opole', 'Uspołecznieni'): 1, ('Turawa', 'Uspołecznieni'): 1, ('Prószków', 'Uspołecznieni'): 3,
         ('Opole', 'Przemysłowi'): 1, ('Turawa', 'Przemysłowi'): 1, ('Prószków', 'Przemysłowi'): 3,
         ('Opole', 'Brak grupy'): 1, ('Turawa', 'Brak grupy'): 1, ('Prószków', 'Brak grupy'): 3}
# Sumy „Razem” z ostatniej strony PDF (a) i (b) – wartości netto i ilości przepisane ręcznie
PDF_RAZEM = {
    'a': {'Dostarczenie wody': (22759537.7, 109202038.34), 'Abonament woda': (365586.4, 2586218.14),
          'Odprowadzenie ścieków': (24356163.5, 216060759.58), 'Abonament ścieki': (443164.2, 2973720.16),
          'Odprowadzenie wód opadowych': (10868389.2681, 56127284.45)},
    'b': {'Odprowadzenie ścieków': (65045.2, 539913.83), 'Abonament ścieki': (3388.0, 42086.40)},
}

# ---------- style ----------
BOLD = Font(bold=True)
H1 = Font(bold=True, size=14)
H2 = Font(bold=True, size=12)
WHITE = Font(bold=True, color='FFFFFF')
FILL_H = PatternFill('solid', fgColor='1F4E78')
FILL_SUB = PatternFill('solid', fgColor='DDEBF7')
FILL_TOT = PatternFill('solid', fgColor='F2F2F2')
FILL_IN = PatternFill('solid', fgColor='FFF2CC')
FILL_BAD = PatternFill('solid', fgColor='FCE4D6')
THIN = Side(style='thin', color='BFBFBF')
BOX = Border(top=THIN, bottom=THIN, left=THIN, right=THIN)
F_M3 = '#,##0.0;[Red]-#,##0.0;"–"'
F_ZL = '#,##0.00;[Red]-#,##0.00;"–"'
F_SZT = '#,##0.0;[Red]-#,##0.0;"–"'
F_CENA = '0.00;[Red]-0.00;"–"'
F_PCT = '0.0%;[Red]-0.0%;"–"'
F_INT = '#,##0;[Red]-#,##0;"–"'


def hdr(ws, row, values, col=1, fill=FILL_H, font=WHITE):
    for i, v in enumerate(values):
        c = ws.cell(row, col + i, v)
        c.fill, c.font, c.border = fill, font, BOX
        c.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)


def widths(ws, w):
    for k, v in w.items():
        ws.column_dimensions[k].width = v


wb = Workbook()

# ================= Dane =================
wd = wb.active
wd.title = 'Dane'
cols = ['Źródło', 'Taryfa', 'Media', 'Typ', 'Asortyment (PDF)', 'Rok taryfowy', 'Rok', 'Miesiąc', 'Okres faktury',
        'Gmina (PDF)', 'Grupa taryfy (PDF)', 'Kategoria odbiorców', 'Cena netto', 'Ilość', 'Wartość netto [zł]',
        'VAT [zł]', 'Wartość brutto [zł]']
hdr(wd, 1, cols)
SRC = {'a': 'PDF (a) – sprzedaż pełna', 'b': 'PDF (b) – 3 wsie Prószków', 'a minus b': 'Korekta: minus PDF (b)'}
ALL.sort(key=lambda r: (r['zrodlo'], r['taryfa'], r['asort'], r['rok'], r['mies'], r['gmina'], r['grupa_pdf'], r['cena'] or 0))
for i, r in enumerate(ALL, start=2):
    vals = [SRC[r['zrodlo']], r['taryfa'], r['media'], r['typ'], r['asort'], r['rok_tar'], r['rok'], r['mies'],
            datetime.date(r['rok'], r['mies'], 1), r['gmina'], r['grupa_pdf'], r['kategoria'], r['cena'],
            r['ilosc'], r['netto'], r['vat'], r['brutto']]
    for j, v in enumerate(vals, start=1):
        wd.cell(i, j, v)
    wd.cell(i, 9).number_format = 'yyyy-mm'
    wd.cell(i, 13).number_format = '0.00####'
    wd.cell(i, 14).number_format = '#,##0.0###'
    for j in (15, 16, 17):
        wd.cell(i, j).number_format = '#,##0.00'
NDATA = len(ALL) + 1
wd.auto_filter.ref = f'A1:Q{NDATA}'
wd.freeze_panes = 'A2'
widths(wd, {'A': 26, 'B': 40, 'C': 13, 'D': 11, 'E': 26, 'F': 26, 'G': 7, 'H': 8, 'I': 10, 'J': 17, 'K': 30, 'L': 17,
            'M': 10, 'N': 14, 'O': 16, 'P': 14, 'Q': 16})


def rng(col):
    return f'Dane!${col}$2:${col}${NDATA}'


R_TAR, R_MED, R_TYP, R_RT, R_ROK, R_MIES, R_KAT, R_ILO, R_NET, R_SRC, R_GM, R_ASO = (
    rng('B'), rng('C'), rng('D'), rng('F'), rng('G'), rng('H'), rng('L'), rng('N'), rng('O'), rng('A'), rng('J'), rng('E'))


def sumifs(val, **crit):
    m = {'tar': R_TAR, 'med': R_MED, 'typ': R_TYP, 'rt': R_RT, 'rok': R_ROK, 'mies': R_MIES, 'kat': R_KAT,
         'src': R_SRC, 'gm': R_GM, 'aso': R_ASO}
    parts = [val] + [f'{m[k]},{v}' for k, v in crit.items()]
    return 'SUMIFS(' + ','.join(parts) + ')'


# python-side aggregation (do kontroli i tekstu)
AGG = defaultdict(float)
for r in ALL:
    for rt in (r['rok_tar'], 'ALL' if r['rok_tar'] != EXTRA else None):
        if rt:
            AGG[(r['taryfa'], r['media'], r['typ'], rt, 'ilosc')] += r['ilosc']
            AGG[(r['taryfa'], r['media'], r['typ'], rt, 'netto')] += r['netto']

# ================= Zestawienie =================
wz = wb.create_sheet('Zestawienie', 0)
wz['A1'] = 'Zestawienie sprzedaży wody i ścieków wg taryf – opłata za 1 m³ i abonament (wartości netto)'
wz['A1'].font = H1
wz['A2'] = ('Źródło: raporty UNISOFT „Sprzedaż ilościowo-wartościowa wg grup” z 11.12.2026: (a) sprzedaż pełna, '
            '(b) 3 wsie gm. Prószków. Okres faktur w PDF: XII 2023 – X 2026. Lata taryfowe VIII–VII. '
            'Bez hurtu, wód opadowych i Aglomeracji Tarnów Opolski (zob. arkusz „Uzgodnienie”).')
wz['A2'].alignment = Alignment(wrap_text=True, vertical='top')
wz.merge_cells('A2:I2')
wz.row_dimensions[2].height = 45
HDR = ['Pozycja', 'J.m.', 'VIII 2023 – VII 2024\n(dane od XII 2023)*', 'VIII 2024 – VII 2025',
       'VIII 2025 – VII 2026\n(rok bazowy modelu)', 'Razem\nXII 2023 – VII 2026', 'Zmiana\nr/r', '',
       'VIII – X 2026\n(informacyjnie, poza okresem)']
KEYS = YEARS + [None, None, None, EXTRA]
row = 4
hdr(wz, row, HDR)
wz.row_dimensions[row].height = 45
row += 1
ZROWS = {}  # (taryfa, wiersz-klucz) -> nr wiersza


def put_line(ws, r, label, unit, kind, taryfa, media, typ, fmt, bold=False, fill=None):
    ws.cell(r, 1, label)
    ws.cell(r, 2, unit)
    for i, key in enumerate(KEYS):
        col = 3 + i
        if i == 3:      # Razem
            f = f'=SUM(C{r}:E{r})'
        elif i == 4:    # zmiana r/r
            f = f'=IF(D{r}=0,"",E{r}/D{r}-1)'
        elif i == 5:
            continue
        else:
            src = R_ILO if kind == 'ilosc' else R_NET
            f = '=' + sumifs(src, tar=f'"{taryfa}"', med=f'"{media}"', typ=f'"{typ}"', rt=f'"{key}"')
        c = ws.cell(r, col, f)
        c.number_format = F_PCT if i == 4 else fmt
    for col in range(1, 10):
        c = ws.cell(r, col)
        c.border = BOX if col != 8 else Border()
        if bold:
            c.font = BOLD
        if fill and col != 8:
            c.fill = fill


def put_formula_line(ws, r, label, unit, ftmpl, fmt, bold=False, fill=None, rr=True):
    """ftmpl: funkcja kol->formuła"""
    ws.cell(r, 1, label)
    ws.cell(r, 2, unit)
    for i in range(7):
        col = 3 + i
        if i == 5:
            continue
        L = gl(col)
        if i == 4:
            c = ws.cell(r, col, f'=IF(OR(D{r}=0,D{r}=""),"",E{r}/D{r}-1)' if rr else None)
            c.number_format = F_PCT
        else:
            c = ws.cell(r, col, ftmpl(L))
            c.number_format = fmt
    for col in range(1, 10):
        c = ws.cell(r, col)
        c.border = BOX if col != 8 else Border()
        if bold:
            c.font = BOLD
        if fill and col != 8:
            c.fill = fill


for t in TARYFY:
    title = {'Opole': 'Taryfa 1: Opole – m. Opole, gm. Komprachcice, część gm. Prószków (Boguszyce, Zimnice Małe, Źlinice)',
             'Turawa': 'Taryfa 2: Turawa – część miejscowości Zawada',
             'Prószków': 'Taryfa 3: Prószków – Ligota Prószkowska, Jaśkowice, Przysiecz (tylko ścieki; plik b)'}[t]
    c = wz.cell(row, 1, title)
    c.font = WHITE
    for col in range(1, 10):
        if col != 8:
            wz.cell(row, col).fill = FILL_H
    row += 1
    for media in ('Woda', 'Ścieki'):
        verb = 'dostarczona woda' if media == 'Woda' else 'odprowadzone ścieki'
        wz.cell(row, 1, media.upper()).font = BOLD
        for col in range(1, 10):
            if col != 8:
                wz.cell(row, col).fill = FILL_SUB
        row += 1
        r_v = row
        put_line(wz, row, f'Opłata za 1 m³ – wolumen ({verb})', 'm³', 'ilosc', t, media, 'm3', F_M3); row += 1
        r_w = row
        put_line(wz, row, 'Opłata za 1 m³ – wartość netto', 'zł', 'netto', t, media, 'm3', F_ZL); row += 1
        put_formula_line(wz, row, 'Średnia cena netto za 1 m³', 'zł/m³',
                         lambda L, a=r_w, b=r_v: f'=IF({L}{b}=0,"",{L}{a}/{L}{b})', F_CENA); row += 1
        r_aq = row
        put_line(wz, row, 'Abonament – liczba naliczonych abonamentów', 'szt.', 'ilosc', t, media, 'abonament', F_SZT); row += 1
        r_aw = row
        put_line(wz, row, 'Abonament – wartość netto', 'zł', 'netto', t, media, 'abonament', F_ZL); row += 1
        put_formula_line(wz, row, 'Średnia stawka abonamentu netto', 'zł/szt.',
                         lambda L, a=r_aw, b=r_aq: f'=IF({L}{b}=0,"",{L}{a}/{L}{b})', F_CENA); row += 1
        r_tot = row
        put_formula_line(wz, row, f'{media} – sprzedaż razem netto (m³ + abonament)', 'zł',
                         lambda L, a=r_w, b=r_aw: f'={L}{a}+{L}{b}', F_ZL, bold=True, fill=FILL_TOT); row += 1
        put_formula_line(wz, row, 'Udział abonamentu w sprzedaży netto', '%',
                         lambda L, a=r_aw, b=r_tot: f'=IF({L}{b}=0,"",{L}{a}/{L}{b})', F_PCT, rr=False); row += 1
        ZROWS[(t, media)] = dict(vol=r_v, val=r_w, aq=r_aq, aw=r_aw, tot=r_tot)
    put_formula_line(wz, row, f'RAZEM taryfa {t} – woda + ścieki netto', 'zł',
                     lambda L, a=ZROWS[(t, 'Woda')]['tot'], b=ZROWS[(t, 'Ścieki')]['tot']: f'={L}{a}+{L}{b}',
                     F_ZL, bold=True, fill=FILL_SUB)
    ZROWS[(t, 'tot')] = row
    row += 2

wz.cell(row, 1, 'RAZEM 3 TARYFY – woda + ścieki netto').font = BOLD
put_formula_line(wz, row, 'RAZEM 3 TARYFY – woda + ścieki netto', 'zł',
                 lambda L: '=' + '+'.join(f'{L}{ZROWS[(t, "tot")]}' for t in TARYFY), F_ZL, bold=True, fill=FILL_TOT)
ZROWS['grand'] = row
row += 2
notes = [
    '* PDF obejmuje faktury od XII 2023. Brakuje VIII–XI 2023, więc rok VIII 2023 – VII 2024 jest niepełny (8 z 12 miesięcy). '
    'Model taryfowy podaje za ten rok 7 201 530 m³ wody w Opolu (arkusz „I Wolumeny”, kol. „25-36”). PDF daje 4 797 866 m³.',
    'Okres = okres faktury z raportu UNISOFT, a nie okres zużycia. Lata VIII 2024 – VII 2025 i VIII 2025 – VII 2026 zgadzają się '
    'z wolumenami modelu co do m³ (zob. „Porównanie z modelem”).',
    'Taryfa Prószków obejmuje tylko ścieki: w pliku (b) nie ma sprzedaży wody, bo WiK nie dostarcza wody do tych wsi.',
    'Sprzedaż gm. Prószków w taryfie Opole = PDF (a) gm. Prószków minus PDF (b). Odjęcie jest widoczne w danych jako źródło „Korekta: minus PDF (b)”.',
    'Wszystkie kwoty netto (bez VAT). Korekty faktur z ujemnymi ilościami są ujęte w okresie faktury korygującej.',
]
for n in notes:
    wz.cell(row, 1, n).alignment = Alignment(wrap_text=True, vertical='top')
    wz.merge_cells(start_row=row, start_column=1, end_row=row, end_column=9)
    wz.row_dimensions[row].height = 30
    row += 1
widths(wz, {'A': 58, 'B': 8, 'C': 18, 'D': 18, 'E': 18, 'F': 19, 'G': 9, 'H': 2, 'I': 18})
wz.freeze_panes = 'C5'

# ================= Wg kategorii =================
wk = wb.create_sheet('Wg kategorii odbiorców', 1)
wk['A1'] = 'Sprzedaż wg kategorii odbiorców (grupa taryfy z raportu UNISOFT) – wartości netto'
wk['A1'].font = H1
wk['A2'] = 'Kategorie: Indywidualni = W1–W6 / S1–S6; Uspołecznieni = W7–W12 / S7–S12; Przemysłowi = S13–S18; Brak grupy = <PUSTE> lub „S” w raporcie.'
row = 4
sub = ['m³', 'm³ netto [zł]', 'abonament [szt.]', 'abonament netto [zł]']
yrs_lab = ['VIII 2023 – VII 2024*', 'VIII 2024 – VII 2025', 'VIII 2025 – VII 2026']
hdr(wk, row, ['Taryfa', 'Media', 'Kategoria'] + [y for y in yrs_lab for _ in sub])
for i in range(3):
    wk.merge_cells(start_row=row, start_column=4 + 4 * i, end_row=row, end_column=7 + 4 * i)
hdr(wk, row + 1, ['', '', ''] + sub * 3)
row += 2
for t in TARYFY:
    for media in ('Woda', 'Ścieki'):
        cats = [k for k in KAT if any(r['taryfa'] == t and r['media'] == media and r['kategoria'] == k for r in ALL)]
        first = row
        for k in cats:
            wk.cell(row, 1, t); wk.cell(row, 2, media); wk.cell(row, 3, k)
            for i, y in enumerate(YEARS):
                for j, (typ, src, fmt) in enumerate((('m3', R_ILO, F_M3), ('m3', R_NET, F_ZL),
                                                     ('abonament', R_ILO, F_SZT), ('abonament', R_NET, F_ZL))):
                    c = wk.cell(row, 4 + 4 * i + j, '=' + sumifs(src, tar=f'"{t}"', med=f'"{media}"', typ=f'"{typ}"',
                                                                  rt=f'"{y}"', kat=f'"{k}"'))
                    c.number_format = fmt
            row += 1
        if cats:
            wk.cell(row, 1, t); wk.cell(row, 2, media); wk.cell(row, 3, 'Razem')
            for col in range(4, 16):
                L = gl(col)
                c = wk.cell(row, col, f'=SUM({L}{first}:{L}{row - 1})')
                c.number_format = wk.cell(first, col).number_format
            for col in range(1, 16):
                wk.cell(row, col).font = BOLD
                wk.cell(row, col).fill = FILL_TOT
            row += 1
    row += 1
wk.cell(row, 1, '* VIII 2023 – VII 2024: dane od XII 2023 (rok niepełny).')
widths(wk, {'A': 11, 'B': 9, 'C': 15, **{gl(c): 14 for c in range(4, 16)}})
wk.freeze_panes = 'D6'

# ================= Miesięcznie =================
wm = wb.create_sheet('Miesięcznie', 2)
wm['A1'] = 'Sprzedaż miesięczna wg okresu faktury – wartości netto'
wm['A1'].font = H1
months = sorted({(r['rok'], r['mies']) for r in ALL})
blocks = [(t, m) for t in TARYFY for m in ('Woda', 'Ścieki') if not (t == 'Prószków' and m == 'Woda')]
sub = ['m³', 'm³ netto [zł]', 'abon. [szt.]', 'abon. netto [zł]']
hdr(wm, 3, ['Rok', 'Mies.', 'Okres', 'Rok taryfowy'] + [f'{t} – {m}' for t, m in blocks for _ in sub])
for i in range(len(blocks)):
    wm.merge_cells(start_row=3, start_column=5 + 4 * i, end_row=3, end_column=8 + 4 * i)
hdr(wm, 4, ['', '', '', ''] + sub * len(blocks))
row = 5
for (y, m) in months:
    rt = next(r['rok_tar'] for r in ALL if r['rok'] == y and r['mies'] == m)
    wm.cell(row, 1, y); wm.cell(row, 2, m); wm.cell(row, 3, f'{MIES[m - 1]} {y}'); wm.cell(row, 4, rt)
    for i, (t, med) in enumerate(blocks):
        for j, (typ, src, fmt) in enumerate((('m3', R_ILO, F_M3), ('m3', R_NET, F_ZL),
                                             ('abonament', R_ILO, F_SZT), ('abonament', R_NET, F_ZL))):
            c = wm.cell(row, 5 + 4 * i + j, '=' + sumifs(src, tar=f'"{t}"', med=f'"{med}"', typ=f'"{typ}"',
                                                          rok=f'$A{row}', mies=f'$B{row}'))
            c.number_format = fmt
    if rt == EXTRA:
        for col in range(1, 5):
            wm.cell(row, col).fill = FILL_IN
    row += 1
last = row - 1
wm.cell(row, 3, 'Razem XII 2023 – X 2026').font = BOLD
for col in range(5, 5 + 4 * len(blocks)):
    L = gl(col)
    c = wm.cell(row, col, f'=SUM({L}5:{L}{last})')
    c.number_format = wm.cell(5, col).number_format
    c.font = BOLD
    c.fill = FILL_TOT
wm.cell(row + 2, 1, 'Wiersze z żółtym tłem (VIII–X 2026) wykraczają poza okres VIII 2023 – VII 2026. '
                    'Odbiorcy indywidualni są fakturowani co 2 miesiące (Opole, Turawa) lub co kwartał (3 wsie Prószkowa), '
                    'dlatego wartości miesięczne się wahają.')
widths(wm, {'A': 6, 'B': 6, 'C': 16, 'D': 22, **{gl(c): 13 for c in range(5, 5 + 4 * len(blocks))}})
wm.freeze_panes = 'E5'

# ================= Prószków – odjęcie =================
wp = wb.create_sheet('Prószków – odjęcie', 3)
wp['A1'] = 'Gmina Prószków: podział sprzedaży ścieków między taryfę Opole i taryfę Prószków'
wp['A1'].font = H1
hdr(wp, 3, ['Pozycja', 'J.m.'] + ['VIII 2023 – VII 2024*', 'VIII 2024 – VII 2025', 'VIII 2025 – VII 2026', 'VIII–X 2026', 'Razem XII 2023 – X 2026'])
row = 4
for typ, lab in (('m3', 'Odprowadzone ścieki'), ('abonament', 'Abonament ścieki')):
    for kind, unit, src, fmt in (('ilość', 'm³' if typ == 'm3' else 'szt.', R_ILO, F_M3), ('wartość netto', 'zł', R_NET, F_ZL)):
        lines = [
            (f'{lab} – {kind}: PDF (a), gm. Prószków ogółem', dict(src='"PDF (a) – sprzedaż pełna"', gm='"Prószków"')),
            (f'{lab} – {kind}: PDF (b), 3 wsie → taryfa Prószków', dict(src='"PDF (b) – 3 wsie Prószków"')),
        ]
        r0 = row
        for label, crit in lines:
            wp.cell(row, 1, label); wp.cell(row, 2, unit)
            for i, y in enumerate(YEARS + [EXTRA]):
                c = wp.cell(row, 3 + i, '=' + sumifs(src, typ=f'"{typ}"', med='"Ścieki"', rt=f'"{y}"', **crit))
                c.number_format = fmt
            c = wp.cell(row, 7, f'=SUM(C{row}:F{row})'); c.number_format = fmt
            row += 1
        wp.cell(row, 1, f'{lab} – {kind}: (a) − (b) → taryfa Opole (Boguszyce, Zimnice Małe, Źlinice)').font = BOLD
        wp.cell(row, 2, unit)
        for col in range(3, 8):
            L = gl(col)
            c = wp.cell(row, col, f'={L}{r0}-{L}{r0 + 1}')
            c.number_format = fmt
            c.font = BOLD
            c.fill = FILL_TOT
        row += 2
wp.cell(row, 1, ('Uwaga: wszystkie wiersze z PDF (b) mają odpowiednik w PDF (a) (ten sam okres, grupa i cena). Na poziomie pojedynczej ceny '
                 'po odjęciu zostaje 18 drobnych pozycji ujemnych (łącznie ok. −2,6 tys. zł netto). To korekty faktur 3 wsi '
                 'netowane w (a) z bieżącą sprzedażą pozostałych miejscowości gminy. Po zsumowaniu do miesiąca i grupy nie mają istotnego wpływu.'))
wp.cell(row, 1).alignment = Alignment(wrap_text=True, vertical='top')
wp.merge_cells(start_row=row, start_column=1, end_row=row, end_column=7)
wp.row_dimensions[row].height = 60
widths(wp, {'A': 82, 'B': 6, 'C': 18, 'D': 18, 'E': 18, 'F': 14, 'G': 20})

# ================= Uzgodnienie =================
wu = wb.create_sheet('Uzgodnienie', 4)
wu['A1'] = 'Uzgodnienie z sumami „Razem” w PDF oraz podział sprzedaży z pliku (a)'
wu['A1'].font = H1
wu['A2'] = ('Parser odczytał każdy wiersz cenowy raportu. Sumy kontrolne: wszystkie 2 660 podsum (okres / gmina / grupa) w PDF (a) '
            'i 189 w PDF (b) zgadzają się z sumą wierszy co do grosza.')
row = 4
hdr(wu, row, ['Plik', 'Asortyment', 'Ilość – PDF „Razem”', 'Ilość – dane', 'Różnica', 'Netto – PDF „Razem” [zł]', 'Netto – dane [zł]', 'Różnica'])
row += 1
for f, d in PDF_RAZEM.items():
    s = 'PDF (a) – sprzedaż pełna' if f == 'a' else 'PDF (b) – 3 wsie Prószków'
    for aso, (q, n) in d.items():
        wu.cell(row, 1, s); wu.cell(row, 2, aso)
        wu.cell(row, 3, q).number_format = F_M3
        wu.cell(row, 4, '=' + sumifs(R_ILO, src=f'"{s}"', aso=f'"{aso}"')).number_format = F_M3
        wu.cell(row, 5, f'=ROUND(D{row}-C{row},2)').number_format = F_M3
        wu.cell(row, 6, n).number_format = F_ZL
        wu.cell(row, 7, '=' + sumifs(R_NET, src=f'"{s}"', aso=f'"{aso}"')).number_format = F_ZL
        wu.cell(row, 8, f'=ROUND(G{row}-F{row},2)').number_format = F_ZL
        for col in (3, 6):
            wu.cell(row, col).fill = FILL_IN
        row += 1
row += 1
wu.cell(row, 1, 'Podział sprzedaży netto z PDF (a) na taryfy i pozycje spoza zadania 5 (XII 2023 – X 2026)').font = H2
row += 1
buckets = ['Opole', 'Turawa', 'Poza zad. 5 – hurt', 'Poza zad. 5 – Aglomeracja Tarnów Opolski',
           'Poza zad. 5 – wody opadowe', 'Poza zad. 5 – nieprzypisane (<PUSTE>)']
asos = ['Dostarczenie wody', 'Abonament woda', 'Odprowadzenie ścieków', 'Abonament ścieki', 'Odprowadzenie wód opadowych']
hdr(wu, row, ['Grupa (przed odjęciem pliku b)', 'Zawartość'] + asos + ['Razem netto [zł]'])
row += 1
desc = {'Opole': 'Opole-miasto, Komprachcice, gm. Prószków (z 3 wsiami)',
        'Turawa': 'gm. Turawa (Zawada)',
        'Poza zad. 5 – hurt': 'grupy „Hurt Woda”, „Hurt Ścieki”: Opole-miasto, Komprachcice, Dąbrowa, Łubniany',
        'Poza zad. 5 – Aglomeracja Tarnów Opolski': 'odbiorcy detaliczni gm. Izbicko i Tarnów Opolski (odrębna taryfa)',
        'Poza zad. 5 – wody opadowe': 'Deszczówka – Opole-miasto i <PUSTE>',
        'Poza zad. 5 – nieprzypisane (<PUSTE>)': 'gmina <PUSTE> w raporcie (40 m³ ścieków)'}
b0 = row
for b in buckets:
    wu.cell(row, 1, b); wu.cell(row, 2, desc[b])
    for i, aso in enumerate(asos):
        wu.cell(row, 3 + i, '=' + sumifs(R_NET, src='"PDF (a) – sprzedaż pełna"', tar=f'"{b}"', aso=f'"{aso}"')).number_format = F_ZL
    wu.cell(row, 8, f'=SUM(C{row}:G{row})').number_format = F_ZL
    row += 1
wu.cell(row, 1, 'Razem PDF (a)').font = BOLD
for col in range(3, 9):
    L = gl(col)
    c = wu.cell(row, col, f'=SUM({L}{b0}:{L}{row - 1})'); c.number_format = F_ZL; c.font = BOLD; c.fill = FILL_TOT
row += 1
wu.cell(row, 1, 'Kontrola: różnica do PDF „Razem”')
for i, aso in enumerate(asos):
    L = gl(3 + i)
    pr = 5 + list(PDF_RAZEM['a']).index(aso)
    wu.cell(row, 3 + i, f'=ROUND({L}{row - 1}-F{pr},2)').number_format = F_ZL
row += 2
wu.cell(row, 1, 'Pozycje spoza zadania 5 do potwierdzenia z WiK:').font = H2
row += 1
for t in [
    'Hurt (odbiór ścieków od gmin ościennych, sprzedaż hurtowa wody) nie jest grupą taryfową w projektach taryf Opole i Turawa. '
    'W modelu jest ujęty osobno (I Wolumeny, kol. „Hurt”). Został pominięty w trzech grupach taryfowych.',
    'Gm. Izbicko i Tarnów Opolski to Aglomeracja Tarnów Opolski (ATO) z własnymi cenami (np. 15–20 zł/m³ ścieków). Nie należą do żadnej z trzech taryf.',
    'Grupa <PUSTE> przy gminie Opole-miasto (ok. 83 tys. zł wody i 96 tys. zł ścieków) jest ujęta w taryfie Opole jako „Brak grupy”.',
]:
    wu.cell(row, 1, '• ' + t).alignment = Alignment(wrap_text=True, vertical='top')
    wu.merge_cells(start_row=row, start_column=1, end_row=row, end_column=8)
    wu.row_dimensions[row].height = 32
    row += 1
widths(wu, {'A': 40, 'B': 52, 'C': 18, 'D': 18, 'E': 18, 'F': 20, 'G': 20, 'H': 18})

# ================= Porównanie z modelem =================
wpm = wb.create_sheet('Porównanie z modelem', 5)
wpm['A1'] = 'Porównanie wolumenów z PDF z modelem taryfowym (arkusz „I Wolumeny”, wiersze „Wykonanie …”)'
wpm['A1'].font = H1
wpm['A2'] = ('W modelu kolumna „1-12” odpowiada okresowi VIII 2025 – VII 2026, a „13-24” okresowi VIII 2024 – VII 2025 '
             '(potwierdzone zgodnością co do m³). Opole – ścieki: model obejmuje dodatkowo kolumnę „Przekroczenia” '
             '(1 181 895,5 m³ ścieków przemysłowych o przekroczonych parametrach). Tu jest pominięta, bo nie jest odrębną sprzedażą.')
wpm['A2'].alignment = Alignment(wrap_text=True, vertical='top')
wpm.merge_cells('A2:L2')
wpm.row_dimensions[2].height = 45
row = 4
hdr(wpm, row, ['Taryfa / obszar', 'Media', 'Kategoria', 'Rok taryfowy', 'm³ – PDF', 'm³ – model', 'Różnica m³',
               'Abon. naliczone – PDF', 'Abon. naliczone – model', 'Różnica', 'Liczba odbiorców – model', 'Okres rozl. (mies.) – model'])
row += 1
AREA = {'Opole': 'Opole (AO)', 'Turawa': 'Turawa (AT)', 'Prószków': 'Prószków (AP)'}
for t in TARYFY:
    for media in ('Woda', 'Ścieki'):
        for y in YEARS[1:][::-1]:
            first = row
            for k in ['Indywidualni', 'Uspołecznieni', 'Przemysłowi', 'Brak grupy']:
                m = MODEL.get(f'{t}|{media}|{k}|{y}')
                has_pdf = any(r['taryfa'] == t and r['media'] == media and r['kategoria'] == k for r in ALL)
                if not has_pdf and not (m and (m['m3'] or m['nal'])):
                    continue
                wpm.cell(row, 1, AREA[t]); wpm.cell(row, 2, media); wpm.cell(row, 3, k); wpm.cell(row, 4, y)
                wpm.cell(row, 5, '=' + sumifs(R_ILO, tar=f'"{t}"', med=f'"{media}"', typ='"m3"', rt=f'"{y}"', kat=f'"{k}"')).number_format = F_M3
                wpm.cell(row, 6, m['m3'] if m else 0).number_format = F_M3
                wpm.cell(row, 7, f'=E{row}-F{row}').number_format = F_M3
                wpm.cell(row, 8, '=' + sumifs(R_ILO, tar=f'"{t}"', med=f'"{media}"', typ='"abonament"', rt=f'"{y}"', kat=f'"{k}"')).number_format = F_SZT
                wpm.cell(row, 9, m['nal'] if m else 0).number_format = F_SZT
                wpm.cell(row, 10, f'=H{row}-I{row}').number_format = F_SZT
                wpm.cell(row, 11, m['odb'] if m else 0).number_format = F_SZT
                wpm.cell(row, 12, ', '.join(str(int(x)) for x in m['okres']) if m and m['okres'] else '')
                for col in (6, 9, 11):
                    wpm.cell(row, col).fill = FILL_IN
                row += 1
            if row > first:
                wpm.cell(row, 1, AREA[t]); wpm.cell(row, 2, media); wpm.cell(row, 3, 'Razem'); wpm.cell(row, 4, y)
                for col in range(5, 12):
                    L = gl(col)
                    c = wpm.cell(row, col, f'=SUM({L}{first}:{L}{row - 1})')
                    c.number_format = wpm.cell(first, col).number_format
                for col in range(1, 13):
                    wpm.cell(row, col).font = BOLD
                    wpm.cell(row, col).fill = FILL_TOT
                row += 1
row += 1
wpm.cell(row, 1, ('Żółte kolumny: wartości przepisane z modelu „OPOLE 25.11.2026 r/Taryfa_wersja_edytowalna_Opole.xlsx”, arkusz „I Wolumeny”: '
                  'wolumen w wierszach 8–10 i 58–60, liczba odbiorców w wierszach 23–25 i 73–75, abonamenty naliczone w wierszach 38–40 i 88–90. '
                  'Kolumny bloków: AO F:AO, AT DL:EV, AP EW:GG. Różnice w podziale na kategorie wynikają z grupy <PUSTE> w raporcie UNISOFT; '
                  'sumy dla taryfy są zgodne.'))
wpm.cell(row, 1).alignment = Alignment(wrap_text=True, vertical='top')
wpm.merge_cells(start_row=row, start_column=1, end_row=row, end_column=12)
wpm.row_dimensions[row].height = 60
widths(wpm, {'A': 15, 'B': 8, 'C': 15, 'D': 21, 'E': 14, 'F': 14, 'G': 12, 'H': 14, 'I': 14, 'J': 11, 'K': 14, 'L': 13})
wpm.freeze_panes = 'E5'

# ================= Odbiorcy (szacunek) =================
wo = wb.create_sheet('Odbiorcy (szacunek)', 6)
wo['A1'] = 'Szacunek liczby odbiorców na podstawie liczby naliczonych abonamentów'
wo['A1'].font = H1
wo['A2'] = ('Metoda modelu taryfowego: liczba odbiorców = liczba naliczonych abonamentów w roku ÷ liczba okresów rozliczeniowych w roku '
            '(12 ÷ okres rozliczeniowy w miesiącach). Okresy rozliczeniowe przyjęto z arkusza „I Wolumeny” (wiersze 7 i 57): '
            'Opole i Turawa – indywidualni 2 mies., pozostali 1 mies.; Prószków (3 wsie) – 3 mies. Parametr w kolumnie D można zmienić.')
wo['A2'].alignment = Alignment(wrap_text=True, vertical='top')
wo.merge_cells('A2:K2')
wo.row_dimensions[2].height = 45
row = 4
hdr(wo, row, ['Taryfa', 'Media', 'Kategoria', 'Okres rozl. [mies.]', 'Abon. VIII 23–VII 24*', 'Abon. VIII 24–VII 25',
              'Abon. VIII 25–VII 26', 'Odbiorcy VIII 23–VII 24* (szac.)', 'Odbiorcy VIII 24–VII 25 (szac.)',
              'Odbiorcy VIII 25–VII 26 (szac.)', 'Model: odbiorcy VIII 25–VII 26'])
wo.row_dimensions[row].height = 45
row += 1
for t in TARYFY:
    for media in ('Woda', 'Ścieki'):
        if (t, media) not in blocks:
            continue
        first = row
        for k in KAT:
            if not any(r['taryfa'] == t and r['media'] == media and r['kategoria'] == k and r['typ'] == 'abonament' for r in ALL):
                continue
            wo.cell(row, 1, t); wo.cell(row, 2, media); wo.cell(row, 3, k)
            c = wo.cell(row, 4, OKRES[(t, k)]); c.fill = FILL_IN
            for i, y in enumerate(YEARS):
                wo.cell(row, 5 + i, '=' + sumifs(R_ILO, tar=f'"{t}"', med=f'"{media}"', typ='"abonament"', rt=f'"{y}"', kat=f'"{k}"')).number_format = F_SZT
                L = gl(5 + i)
                # rok niepełny: XII 2023 – VII 2024 = 8 mies.
                months_in = 8 if i == 0 else 12
                wo.cell(row, 8 + i, f'=IF($D{row}=0,"",{L}{row}/({months_in}/$D{row}))').number_format = F_INT
            m = MODEL.get(f'{t}|{media}|{k}|{YEARS[2]}')
            c = wo.cell(row, 11, m['odb'] if m else 0); c.number_format = F_INT; c.fill = FILL_IN
            row += 1
        wo.cell(row, 1, t); wo.cell(row, 2, media); wo.cell(row, 3, 'Razem')
        for col in range(5, 12):
            L = gl(col)
            c = wo.cell(row, col, f'=SUM({L}{first}:{L}{row - 1})')
            c.number_format = F_SZT if col < 8 else F_INT
        for col in range(1, 12):
            wo.cell(row, col).font = BOLD
            wo.cell(row, col).fill = FILL_TOT
        row += 1
row += 1
wo.cell(row, 1, ('* VIII 2023 – VII 2024: PDF obejmuje tylko XII 2023 – VII 2024 (8 mies.). Szacunek przeliczono na 8 miesięcy, '
                 'więc wynik jest orientacyjny. Faktury korygujące (ujemne ilości) zaniżają szacunek w okresie korekty.'))
wo.cell(row, 1).alignment = Alignment(wrap_text=True)
wo.merge_cells(start_row=row, start_column=1, end_row=row, end_column=11)
wo.row_dimensions[row].height = 30
row += 2
# kroczące 12 miesięcy
wo.cell(row, 1, 'Szacunek kroczący – liczba odbiorców wg sumy abonamentów z ostatnich 12 miesięcy faktur').font = H2
row += 1
series = [(t, m) for t, m in blocks]
hdr(wo, row, ['Okres (koniec 12 mies.)', '', ''] + [f'{t} – {m}' for t, m in series])
row += 1
mlist = months
for idx in range(11, len(mlist)):
    y, m = mlist[idx]
    y0, m0 = mlist[idx - 11]
    wo.cell(row, 1, f'{MIES[m0 - 1][:3]} {y0} – {MIES[m - 1][:3]} {y}')
    for j, (t, med) in enumerate(series):
        terms = []
        for k in KAT:
            if not any(r['taryfa'] == t and r['media'] == med and r['kategoria'] == k and r['typ'] == 'abonament' for r in ALL):
                continue
            # suma 12 mies. z arkusza Dane po kluczu rok*100+mies – SUMPRODUCT
            terms.append(f'SUMPRODUCT(({R_TAR}="{t}")*({R_MED}="{med}")*({R_TYP}="abonament")*({R_KAT}="{k}")'
                         f'*(({R_ROK}*100+{R_MIES})>={y0 * 100 + m0})*(({R_ROK}*100+{R_MIES})<={y * 100 + m}),{R_ILO})/(12/{OKRES[(t, k)]})')
        c = wo.cell(row, 4 + j, '=' + '+'.join(terms))
        c.number_format = F_INT
    row += 1
widths(wo, {'A': 24, 'B': 8, 'C': 15, 'D': 14, **{gl(c): 15 for c in range(5, 12)}})

# ================= Opis =================
wi = wb.create_sheet('Opis i założenia', 0)
wi['A1'] = 'WiK Opole – zestawienie sprzedaży wody i ścieków dla trzech grup taryfowych (zadanie 5)'
wi['A1'].font = H1
lines = [
    ('Zakres', None),
    ('Taryfa 1 – Opole', 'Woda i ścieki: m. Opole. Ścieki: gm. Komprachcice (Domecko, Komprachcice, Ochodze, Wawelno) i gm. Prószków '
                         '(Boguszyce, Zimnice Małe, Źlinice). Zakres wg projektu taryfy (zał. 1 do wniosku Opole).'),
    ('Taryfa 2 – Turawa', 'Woda i ścieki: część miejscowości Zawada (gmina Turawa w raporcie UNISOFT).'),
    ('Taryfa 3 – Prószków', 'Ścieki: Ligota Prószkowska, Jaśkowice, Przysiecz, w całości z pliku (b). Te same pozycje odjęto od gm. Prószków z pliku (a).'),
    ('Rozbicie', 'Opłata za 1 m³: wolumen (m³) i wartość netto. Abonament: liczba naliczonych abonamentów (kolumna „Ilość” w raporcie) i wartość netto.'),
    ('Źródła', None),
    ('PDF (a)', 'Sprzedaż/Sprzedaż - wszystko razem w tym 3 wsie z Prószkowa.pdf (161 stron, 4 386 wierszy cenowych)'),
    ('PDF (b)', 'Sprzedaż/Sprzedaż - tylko 3 wsie z Prószkowa.pdf (9 stron, 182 wiersze cenowe)'),
    ('Model', 'OPOLE 25.11.2026 r/Taryfa_wersja_edytowalna_Opole.xlsx, arkusz „I Wolumeny” – tylko do porównania i do okresów rozliczeniowych'),
    ('Arkusze', None),
    ('Zestawienie', 'Wynik główny: 3 taryfy × woda/ścieki × (m³: wolumen, wartość, cena; abonament: liczba, wartość) w latach taryfowych VIII–VII.'),
    ('Wg kategorii odbiorców', 'To samo w podziale na odbiorców indywidualnych, uspołecznionych i przemysłowych.'),
    ('Miesięcznie', 'Szereg miesięczny wg okresu faktury, XII 2023 – X 2026.'),
    ('Prószków – odjęcie', 'Sprawdzenie odjęcia: gm. Prószków (a) − 3 wsie (b) = część gm. Prószków w taryfie Opole.'),
    ('Uzgodnienie', 'Zgodność z sumami „Razem” w PDF i podział całego pliku (a), łącznie z pozycjami spoza zadania.'),
    ('Porównanie z modelem', 'Wolumeny i abonamenty z PDF wobec wierszy „Wykonanie” w modelu taryfowym.'),
    ('Odbiorcy (szacunek)', 'Szacowana liczba odbiorców wg lat i w ujęciu kroczącym 12 miesięcy.'),
    ('Dane', 'Wszystkie wiersze z PDF po normalizacji (z filtrem). Pozostałe arkusze liczą się z niego formułami SUMIFS.'),
    ('Kwestie do wyjaśnienia z WiK', None),
    ('1. Okres', 'Raporty obejmują faktury z XII 2023 – X 2026, a nie VIII 2023 – VII 2026. Brakuje VIII–XI 2023, a VIII–X 2026 wykracza poza okres. '
                 'Pełne lata VIII 2024 – VII 2025 i VIII 2025 – VII 2026 są kompletne i zgodne z modelem. '
                 'Do uzupełnienia roku VIII 2023 – VII 2024 potrzebny jest raport za VIII–XI 2023.'),
    ('2. Okres faktury a okres zużycia', 'Raport grupuje sprzedaż wg okresu faktury. Model taryfowy używa tej samej konwencji (wolumeny są zgodne co do m³).'),
    ('3. Hurt', 'Grupy „Hurt Woda” i „Hurt Ścieki” (Opole-miasto, Komprachcice, Dąbrowa, Łubniany) pominięto, bo nie są grupami taryfowymi '
                'w projektach taryf. Są pokazane w arkuszu „Uzgodnienie”.'),
    ('4. Izbicko, Tarnów Opolski', 'Odbiorcy Aglomeracji Tarnów Opolski (odrębne ceny) pominięto. Są pokazani w arkuszu „Uzgodnienie”.'),
    ('5. Grupa <PUSTE>', 'Pozycje bez grupy taryfowej przy gminie Opole-miasto są ujęte w taryfie Opole jako „Brak grupy”. '
                         '40 m³ ścieków z gminą <PUSTE> pozostawiono jako nieprzypisane.'),
    ('Metoda', None),
    ('Odczyt PDF', 'pdftotext -layout, normalizacja rozbitych słów („Kw iecień”, „Turaw a”), rozpoznanie poziomów wg wcięć. '
                   'Każdy wiersz cenowy przypisano do asortymentu, okresu, gminy i grupy. Kontrola: wszystkie podsumy i sumy „Razem” zgodne co do grosza.'),
    ('Skrypty', 'Wyniki/Zadanie 5 - Sprzedaż/skrypty/ (parse.py, build.py, excel.py). Pozwalają odtworzyć plik po otrzymaniu nowych raportów.'),
]
row = 3
for a, b in lines:
    if b is None:
        row += 1
        c = wi.cell(row, 1, a); c.font = WHITE; c.fill = FILL_H
        wi.cell(row, 2).fill = FILL_H
    else:
        wi.cell(row, 1, a).font = BOLD
        c = wi.cell(row, 2, b); c.alignment = Alignment(wrap_text=True, vertical='top')
        wi.cell(row, 1).alignment = Alignment(vertical='top', wrap_text=True)
        wi.row_dimensions[row].height = max(15, 15 * (len(b) // 110 + 1))
    row += 1
widths(wi, {'A': 30, 'B': 120})

wb.move_sheet('Dane', offset=len(wb.sheetnames))
wb.active = 1
wb.save(OUT)
print('zapisano', OUT)
