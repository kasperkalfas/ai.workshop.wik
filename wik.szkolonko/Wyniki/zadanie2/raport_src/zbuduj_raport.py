"""Składa raport Word z zadania 2 z plików markdown (kroki 1–5).

Uruchomienie (z katalogu projektu):
  uv run --with python-docx python Wyniki/zadanie2/raport_src/zbuduj_raport.py
"""
from __future__ import annotations

import re
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

HERE = Path(__file__).resolve().parent
Z2 = HERE.parent
OUT = Z2 / "Zad2_Raport_zalecenia_abonament.docx"
NAVY = RGBColor(0x1F, 0x4E, 0x78)
FONT = "Calibri"


# ------------------------------------------------------------------ złożenie treści
def czytaj(p: Path) -> list[str]:
    return p.read_text(encoding="utf-8").splitlines()


def krok3() -> list[str]:
    L = czytaj(Z2 / "Zad2_krok3_zalecenia.md")
    start = next(i for i, l in enumerate(L) if l.startswith("## Zalecenie A"))
    out = ["# 4. Zalecenia do wdrożenia w systemie księgowym", ""]
    for l in L[start:]:
        if l.startswith("**Następne kroki planu"):
            continue
        out.append(l)
    return out


def krok45() -> list[str]:
    L = czytaj(Z2 / "Zad2_krok4-5_harmonogram_ryzyka.md")
    out = []
    on = False
    for l in L:
        if l.startswith("# Krok 4."):
            on = True
            out.append("# 5. Harmonogram wdrożenia")
            continue
        if l.startswith("# Krok 5."):
            out.append("# 6. Ryzyka i kontrola")
            continue
        if l.startswith("## Podsumowanie zadania 2"):
            break
        if on:
            out.append(l)
    return out


ROZDZ7 = """# 7. Pytania do Spółki i załączniki

## 7.1. Sprawy do potwierdzenia przed wdrożeniem

1. Na jakie konto przeciwstawne trafiają dziś rozliczenia `503-41/42/43-…-00000`? Tego konta nie ma w zestawieniu `Koszty.xlsx`. W raporcie przyjęto, że jest to koszt własny abonamentu (72143 / 72243).
2. Czy numery analityk 72144 i 72244 są wolne i czy system pozwala na automatyczne przeksięgowanie procentowe na koniec miesiąca?
3. Odczyty w gminach Izbicko, Komprachcice, Prószków i Tarnów Opolski (503-41-21/31/41/51): czy księgi mają odwzorować model, który dolicza ich lukę do cen Aglomeracji Opole, czy model trzeba poprawić (zalecenie B10)?
4. Jaki zakres robocizny OiM ma przechodzić z Działu Wodomierzy (531-53) do odczytów (zalecenie B9)?
5. Narzut ogólny na abonament: wariant C1 (przeksięgowanie 100% z zachowaniem kont 72143 / 72243) czy C2 (klucz 0%)?
6. Czy BOK (503-44) ma w przyszłości wejść do kalkulacji abonamentu (zalecenie D3)?
7. Potwierdzenie z radcą prawnym podstawy prawnej przeniesienia kosztów abonamentu do ceny za 1 m³ (ryzyko R4).

## 7.2. Załączniki

| Plik | Zawartość |
|---|---|
| `Zad2_krok1_przeniesienie_abonamentu.xlsx` | Pule, przychody i kwota przeniesiona w latach 1–3; rozbicie na pozycje kosztów, grupy i obszary; konta 503-41…45 i 551-71 z ksiąg; porównanie modelu z księgami |
| `Zad2_krok2_mapa_kont.xlsx` | Klucze na lata 1–3, mapa kont „było → ma być”, symulacja na danych 2025/26, wzór księgowań |

Oba pliki są generowane skryptami `krok1_przeniesienie_abonamentu.py` i `krok2_mapa_kont.py` z modelu `Taryfy 24.11.2026.xlsx` i z `Koszty.xlsx`. Plików źródłowych nie zmieniano.
"""

lines = czytaj(HERE / "cz1_streszczenie_model_mapa.md") + [""] + krok3() + [""] + krok45() + [""] + ROZDZ7.splitlines()
lines = [l for l in lines if l.strip() != "---"]

# ------------------------------------------------------------------ dokument i style
doc = Document()
sec = doc.sections[0]
sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
for side in ("left_margin", "right_margin"):
    setattr(sec, side, Cm(2.0))
sec.top_margin, sec.bottom_margin = Cm(2.0), Cm(2.0)
TEXT_W = 17.0  # cm

st = doc.styles
normal = st["Normal"]
normal.font.name = FONT
normal.font.size = Pt(10.5)
normal.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
normal.paragraph_format.space_after = Pt(4)
normal.paragraph_format.line_spacing = 1.1
for name, size, before, after in (("Heading 1", 16, 0, 10), ("Heading 2", 13, 12, 6), ("Heading 3", 11.5, 10, 4), ("Title", 26, 0, 12)):
    s = st[name]
    s.font.name = FONT
    s.font.size = Pt(size)
    s.font.bold = True
    s.font.color.rgb = NAVY
    rpr = s.element.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts")
        rpr.append(rf)
    for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rf.set(qn(a), FONT)
    s.paragraph_format.space_before = Pt(before)
    s.paragraph_format.space_after = Pt(after)
    s.paragraph_format.keep_with_next = True
for name in ("List Bullet", "List Bullet 2"):
    st[name].font.name = FONT
    st[name].font.size = Pt(10.5)
    st[name].paragraph_format.space_after = Pt(2)

INLINE = re.compile(r"(\*\*.+?\*\*|`[^`]+`)")


def add_runs(p, text, size=None, bold_all=False, color=None):
    text = text.replace("\\*", "*")
    for part in INLINE.split(text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            r = p.add_run(part[2:-2])
            r.bold = True
        elif part.startswith("`") and part.endswith("`"):
            r = p.add_run(part[1:-1])
            r.font.color.rgb = RGBColor(0x40, 0x40, 0x40)
            r.italic = True
        else:
            r = p.add_run(part)
        if bold_all:
            r.bold = True
        if size:
            r.font.size = Pt(size)
        if color:
            r.font.color.rgb = color
    return p


def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear")
    sh.set(qn("w:color"), "auto")
    sh.set(qn("w:fill"), hexcolor)
    tcPr.append(sh)


def cell_margins(table, top=40, bottom=40, left=70, right=70):
    tblPr = table._tbl.tblPr
    m = OxmlElement("w:tblCellMar")
    for k, v in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        e = OxmlElement(f"w:{k}")
        e.set(qn("w:w"), str(v))
        e.set(qn("w:type"), "dxa")
        m.append(e)
    tblPr.append(m)


def repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    h = OxmlElement("w:tblHeader")
    h.set(qn("w:val"), "true")
    trPr.append(h)
    cant = OxmlElement("w:cantSplit")
    trPr.append(cant)


NUMERIC = re.compile(r"^[\s\*\-–+]*[\d][\d\s,.%/±p.]*(mln zł|tys\. zł|zł)?[\s\*]*$")
_NUM = NUMERIC
class _N:
    @staticmethod
    def match(t):
        return None if re.search(r"\d\.\d\d\.\d{4}", t) else _NUM.match(t)
NUMERIC = _N


def add_table(rows):
    ncol = len(rows[0])
    size = 9 if ncol <= 4 else (8.5 if ncol <= 6 else 8)
    # szerokości: proporcjonalnie do długości treści (z ograniczeniem)
    lens = []
    for j in range(ncol):
        col = [re.sub(r"[*`]", "", r[j]) if j < len(r) else "" for r in rows]
        mx = max(len(c) for c in col)
        word = max(len(w) for c in col for w in (c.split() or [""]))
        num = max((len(c) for c in col[1:] if NUMERIC.match(c)), default=0)
        lens.append(max(min(mx, 60), word + 2, num + 2, 5))
    char_cm = 0.2 * size / 9
    need = []
    for j in range(ncol):
        col = [re.sub(r"[*`]", "", r[j]) if j < len(r) else "" for r in rows]
        tok = max(len(w) for c in col for w in (c.split() or [""]))
        num = max((len(c) for c in col[1:] if NUMERIC.match(c)), default=0)
        need.append((max(tok, num, 2) + 1.5) * char_cm + 0.25)
    rest = max(TEXT_W - sum(need), 0)
    extra = [max(l - (n - 0.25) / char_cm, 0) for l, n in zip(lens, need)]
    te = sum(extra) or 1
    widths = [n + rest * e / te for n, e in zip(need, extra)]
    sc = TEXT_W / sum(widths)
    widths = [w * sc for w in widths]
    t = doc.add_table(rows=len(rows), cols=ncol)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    cell_margins(t)
    for i, r in enumerate(rows):
        for j in range(ncol):
            txt = r[j] if j < len(r) else ""
            c = t.cell(i, j)
            c.width = Cm(widths[j])
            p = c.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            if i == 0:
                add_runs(p, txt, size=size, bold_all=True, color=RGBColor(0xFF, 0xFF, 0xFF))
                shade(c, "1F4E78")
            else:
                if NUMERIC.match(txt):
                    txt = re.sub(r"(?<=\d) (?=\d)", "\u00a0", txt)
                add_runs(p, txt, size=size)
                if NUMERIC.match(txt) and j > 0:
                    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        if i > 0:
            cells = [x for x in r if x.strip()]
            if cells and all(x.startswith("**") and x.endswith("**") for x in cells):
                for jj in range(ncol):
                    shade(t.cell(i, jj), "FFF2CC")
        if i == 0:
            repeat_header(t.rows[0])
    for j, w in enumerate(widths):
        t.columns[j].width = Cm(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def add_field(p, instr, placeholder=""):
    r = p.add_run()
    f1 = OxmlElement("w:fldChar")
    f1.set(qn("w:fldCharType"), "begin")
    r._r.append(f1)
    r2 = p.add_run()
    it = OxmlElement("w:instrText")
    it.set(qn("xml:space"), "preserve")
    it.text = instr
    r2._r.append(it)
    r3 = p.add_run()
    f2 = OxmlElement("w:fldChar")
    f2.set(qn("w:fldCharType"), "separate")
    r3._r.append(f2)
    p.add_run(placeholder)
    r4 = p.add_run()
    f3 = OxmlElement("w:fldChar")
    f3.set(qn("w:fldCharType"), "end")
    r4._r.append(f3)


# ------------------------------------------------------------------ strona tytułowa
for _ in range(6):
    doc.add_paragraph()
p = doc.add_paragraph(style="Title")
p.add_run("Przeniesienie kosztów abonamentu do cen za 1 m³ wody i ścieków")
p = doc.add_paragraph()
add_runs(p, "Zalecenia do wdrożenia w systemie księgowym", size=16, color=NAVY)
doc.add_paragraph()
p = doc.add_paragraph()
add_runs(p, "Wodociągi i Kanalizacja Opole — analiza modelu taryfowego, zadanie 2", size=12)
p = doc.add_paragraph()
add_runs(p, "Podstawa: wnioski taryfowe z 24–25.11.2026 r. (taryfa na lata 2027–2030), obroty kont VIII 2023 – VII 2026", size=11)
for _ in range(10):
    doc.add_paragraph()
p = doc.add_paragraph()
add_runs(p, "Opole, 16 grudnia 2026 r.", size=11)
p.add_run().add_break(WD_BREAK.PAGE)

# spis treści
p = doc.add_paragraph(style="Heading 1")
p.add_run("Spis treści")
p = doc.add_paragraph()
toc_items = [m.group(2).replace("**", "") for m in (re.match(r"^(#{1,2})\s+(.*)$", l.strip()) for l in lines) if m]
r0 = p.add_run()
f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin"); r0._r.append(f1)
r1 = p.add_run(); it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = 'TOC \\o "1-2" \\h \\z \\u'; r1._r.append(it)
r2 = p.add_run(); f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "separate"); r2._r.append(f2)
for k, item in enumerate(toc_items):
    rr = p.add_run(("    " if not re.match(r"^\d+\. ", item) else "") + item)
    if re.match(r"^\d+\. ", item):
        rr.bold = True
    if k < len(toc_items) - 1:
        rr.add_break()
r3 = p.add_run(); f3 = OxmlElement("w:fldChar"); f3.set(qn("w:fldCharType"), "end"); r3._r.append(f3)

# nagłówek i stopka (od nowej sekcji, bez strony tytułowej)
new = doc.add_section(WD_SECTION.NEW_PAGE)
new.different_first_page_header_footer = False
doc.sections[0].different_first_page_header_footer = True
hdr = new.header
hdr.is_linked_to_previous = False
hp = hdr.paragraphs[0]
add_runs(hp, "WiK Opole · Zadanie 2: przeniesienie kosztów abonamentu — zalecenia dla systemu księgowego", size=8, color=RGBColor(0x70, 0x70, 0x70))
ftr = new.footer
ftr.is_linked_to_previous = False
fp = ftr.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
r = fp.add_run("Strona ")
r.font.size = Pt(8)
add_field(fp, "PAGE", "1")

# ------------------------------------------------------------------ treść
i = 0
first_h1 = True
while i < len(lines):
    l = lines[i]
    s = l.strip()
    if not s:
        i += 1
        continue
    if s.startswith("|"):
        block = []
        while i < len(lines) and lines[i].strip().startswith("|"):
            block.append(lines[i].strip())
            i += 1
        rows = [[c.strip() for c in b.strip("|").split("|")] for b in block if not re.match(r"^\|[\s\-:|]+\|$", b)]
        add_table(rows)
        continue
    m = re.match(r"^(#{1,3})\s+(.*)$", s)
    if m:
        lvl = len(m.group(1))
        if lvl == 1 and not first_h1:
            doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        if lvl == 1:
            first_h1 = False
        p = doc.add_paragraph(style=f"Heading {lvl}")
        add_runs(p, m.group(2).replace("**", ""))
        i += 1
        continue
    m = re.match(r"^(\s*)- (.*)$", l)
    if m:
        p = doc.add_paragraph(style="List Bullet 2" if len(m.group(1)) >= 2 else "List Bullet")
        add_runs(p, m.group(2))
        i += 1
        continue
    m = re.match(r"^(\d+)\.\s+(.*)$", s)
    if m:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.75)
        p.paragraph_format.first_line_indent = Cm(-0.6)
        add_runs(p, f"{m.group(1)}.\t{m.group(2)}")
        p.paragraph_format.tab_stops.add_tab_stop(Cm(0.75))
        i += 1
        continue
    if l.startswith("   ") and doc.paragraphs:  # kontynuacja punktu listy
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.75)
        add_runs(p, s)
        i += 1
        continue
    p = doc.add_paragraph()
    add_runs(p, s)
    i += 1

# Word: odśwież pola (spis treści) przy otwarciu
settings = doc.settings.element
uf = OxmlElement("w:updateFields")
uf.set(qn("w:val"), "true")
settings.append(uf)

doc.core_properties.title = "Przeniesienie kosztów abonamentu do cen za 1 m³ — zalecenia dla systemu księgowego"
doc.core_properties.language = "pl-PL"
doc.save(OUT)
print("Zapisano:", OUT)
