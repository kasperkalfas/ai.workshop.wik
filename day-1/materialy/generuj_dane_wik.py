"""Generator fikcyjnych danych do ćwiczeń Dnia 1 (WiK Opole).

Uruchom z folderu day-1/materialy:   python generuj_dane_wik.py
Tworzy (nadpisuje):
  zestawienie_przykladowe.xlsx               - 7 działów, wrzesień 2026, czyste
  zestawienie_miesieczne_PRZYKLAD.xlsx       - 8 działów, wrzesień 2026, 3 celowe błędy
  zestawienie_miesieczne_PODSUMOWANIE.xlsx   - 10 działów, październik 2026, czyste
  zestawienie_roczne_2026.xlsx               - arkusze Wykonanie (I–VIII) i Prognoza (formuły)
  test-claude-code/...                       - pliki do zadań z Claude Code (z podfolderem archiwum)
Wszystkie dane są wymyślone. Klucz odpowiedzi wypisuje się na końcu.
"""
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

HERE = Path(__file__).resolve().parent
NAGLOWEK = ["Dział", "Kwota planowana", "Kwota wykonana", "Miesiąc"]

SIEC_WOD = "Dział Sieci Wodociągowej"
PROD = "Dział Produkcji Wody"
LAB = "Laboratorium"
BOK = "Dział Obsługi Klienta"
TRANSP = "Dział Transportu i Sprzętu"
ADM = "Dział Administracji"
INW = "Dział Inwestycji"
KAN = "Dział Sieci Kanalizacyjnej"
OCZ = "Oczyszczalnia Ścieków"
KOM = "Dział Komunikacji"


def zestawienie(path, arkusz, wiersze):
    wb = Workbook()
    ws = wb.active
    ws.title = arkusz
    ws.append(NAGLOWEK)
    for c in ws[1]:
        c.font = Font(bold=True)
    for w in wiersze:
        ws.append(list(w))
    for col, w in zip("ABCD", (30, 17, 17, 18)):
        ws.column_dimensions[col].width = w
    for row in ws.iter_rows(min_row=2, min_col=2, max_col=3):
        for c in row:
            c.number_format = "#,##0"
    path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(path)


def m(lista, miesiac):
    return [(d, p, w, miesiac) for d, p, w in lista]


WRZESIEN_7 = [(SIEC_WOD, 450000, 486000), (PROD, 620000, 598000), (BOK, 180000, 175000),
              (TRANSP, 95000, 102000), (ADM, 210000, 205000), (INW, 780000, 690000), (KAN, 340000, 355000)]

PRZYKLAD = [(SIEC_WOD, 460000, 512000, "wrzesień 2026"), (PROD, 640000, 615000, "wrzesień 2026"),
            (BOK, 150000, 148000, "2026-09"), (TRANSP, 88000, 95000, "wrzesień 2026"),
            (ADM, 195000, 190000, "wrzesień 2026"), (INW, 820000, 705000, "09.2026"),
            (KAN, 310000, 328000, "wrzesień 2026"), (OCZ, 120000, 118000, None)]

PAZDZIERNIK_10 = [(SIEC_WOD, 500000, 612000), (PROD, 700000, 745000), (LAB, 260000, 298000),
                  (BOK, 190000, 175000), (TRANSP, 100000, 121000), (ADM, 230000, 219000),
                  (INW, 900000, 860000), (KAN, 350000, 402000), (OCZ, 130000, 158000), (KOM, 90000, 97000)]

PAZDZIERNIK_8 = [(SIEC_WOD, 520000, 568000), (PROD, 690000, 675000), (LAB, 250000, 272000),
                 (BOK, 185000, 180000), (TRANSP, 105000, 117000), (ADM, 225000, 219000),
                 (INW, 790000, 745000), (KAN, 340000, 348000)]

WRZESIEN_8 = [(SIEC_WOD, 470000, 495000), (PROD, 630000, 610000), (LAB, 240000, 232000),
              (BOK, 170000, 165000), (TRANSP, 90000, 99000), (ADM, 205000, 198000),
              (INW, 760000, 720000), (KOM, 80000, 86000)]

SIERPIEN_8 = [(SIEC_WOD, 440000, 470000), (PROD, 600000, 585000), (BOK, 160000, 152000),
              (TRANSP, 96000, 110000), (ADM, 200000, 197000), (INW, 700000, 660000),
              (OCZ, 110000, 126000), (KOM, 75000, 73000)]

KOREKTA_LIPIEC = [(SIEC_WOD, 430000, 439000), (PROD, 590000, 575000), (TRANSP, 85000, 96000),
                  (ADM, 195000, 190000), (INW, 680000, 640000)]

# Plik roczny: kody działów kosztowych WiK w kolumnie A, wiersze 6–13 (kolejność wierszy celowo nie wg kodu)
ROCZNE = [
    ("120", "Sieć wodociągowa", 24000000, [1711000, 1942000, 1947000, 2156000, 1702000, 1774000, 2001000, 1974000]),
    ("410", "Administracja", 18500000, [1626000, 1518000, 1602000, 1619000, 1612000, 1535000, 1375000, 1548000]),
    ("110", "Produkcja wody", 62000000, [4408000, 5503000, 4934000, 5500000, 5299000, 5290000, 4563000, 4627000]),
    ("420", "Laboratorium", 3200000, [297000, 293000, 283000, 299000, 260000, 225000, 246000, 263000]),
    ("210", "Sieć kanalizacyjna", 21000000, [1588000, 1675000, 1895000, 1805000, 1738000, 1448000, 1808000, 1626000]),
    ("220", "Oczyszczanie ścieków", 15800000, [1246000, 1237000, 1311000, 1277000, 1126000, 1280000, 1376000, 1317000]),
    ("310", "Obsługa klienta", 7400000, [597000, 675000, 554000, 583000, 677000, 594000, 601000, 510000]),
    ("320", "Transport i sprzęt", 5600000, [414000, 401000, 390000, 481000, 507000, 397000, 470000, 448000]),
]

def roczne(path):
    wb = Workbook()
    ws = wb.active
    ws.title = "Wykonanie"
    ws["A1"] = "Wykonanie kosztów 2026 wg działów – WiK Opole (dane fikcyjne)"
    ws["A1"].font = Font(bold=True, size=13)
    ws["A2"] = "Kwoty w PLN. Miesiące bez danych zostają puste."
    ws["A4"] = "Kody działów kosztowych w kolumnie A, wiersze 6–13 – tak samo jak w szablonie miesięcznym."
    hdr = ["Dział", "Nazwa działu", "Plan roczny"] + ["I", "II", "III", "IV", "V", "VI", "VII", "VIII",
                                                       "IX", "X", "XI", "XII"] + ["Razem", "% planu"]
    for i, h in enumerate(hdr, 1):
        c = ws.cell(row=5, column=i, value=h)
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="1F5C8B")
        c.alignment = Alignment(horizontal="center")
    for r, (kod, nazwa, plan, mies) in enumerate(ROCZNE, start=6):
        ws.cell(row=r, column=1, value=kod)
        ws.cell(row=r, column=2, value=nazwa)
        ws.cell(row=r, column=3, value=plan)
        for k, v in enumerate(mies):
            ws.cell(row=r, column=4 + k, value=v)
        ws.cell(row=r, column=16, value=f"=SUM(D{r}:O{r})")
        ws.cell(row=r, column=17, value=f'=IF(C{r}=0,"",P{r}/C{r})').number_format = "0.0%"
    ws.cell(row=14, column=1, value="Razem").font = Font(bold=True)
    for col in range(3, 17):
        L = get_column_letter(col)
        c = ws.cell(row=14, column=col, value=f"=SUM({L}6:{L}13)")
        c.font = Font(bold=True)
    ws.cell(row=14, column=17, value='=IF(C14=0,"",P14/C14)').number_format = "0.0%"
    for row in ws.iter_rows(min_row=6, max_row=14, min_col=3, max_col=16):
        for c in row:
            c.number_format = "#,##0"
    ws.column_dimensions["A"].width = 8
    ws.column_dimensions["B"].width = 24
    for col in range(3, 17):
        ws.column_dimensions[get_column_letter(col)].width = 12

    p = wb.create_sheet("Prognoza")
    p["A1"] = "Prognoza kosztów rocznych – materiał dla banku i rady nadzorczej (dane fikcyjne)"
    p["A1"].font = Font(bold=True, size=13)
    p["A2"] = "Liczba miesięcy z danymi:"
    p["B2"] = 8
    hdr = ["Dział", "Nazwa działu", "Plan roczny", "Wykonanie narastająco", "Średnia miesięczna",
           "Prognoza roczna", "Odchylenie od planu"]
    for i, h in enumerate(hdr, 1):
        c = p.cell(row=5, column=i, value=h)
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="1F5C8B")
    for r, (kod, nazwa, *_rest) in enumerate(ROCZNE, start=6):
        p.cell(row=r, column=1, value=kod)
        p.cell(row=r, column=2, value=nazwa)
        p.cell(row=r, column=3, value=f"=Wykonanie!C{r}")
        p.cell(row=r, column=4, value=f"=Wykonanie!P{r}")
        p.cell(row=r, column=5, value=f"=D{r}/$B$2")
        p.cell(row=r, column=6, value=f"=E{r}*12")
        p.cell(row=r, column=7, value=f"=F{r}-C{r}")
    p.cell(row=14, column=1, value="Razem").font = Font(bold=True)
    for col in range(3, 8):
        L = get_column_letter(col)
        p.cell(row=14, column=col, value=f"=SUM({L}6:{L}13)").font = Font(bold=True)
    for row in p.iter_rows(min_row=6, max_row=14, min_col=3, max_col=7):
        for c in row:
            c.number_format = "#,##0"
    p.column_dimensions["B"].width = 24
    for col in "CDEFG":
        p.column_dimensions[col].width = 18
    wb.save(path)


def main():
    zestawienie(HERE / "zestawienie_przykladowe.xlsx", "Zestawienie", m(WRZESIEN_7, "wrzesień 2026"))
    zestawienie(HERE / "zestawienie_miesieczne_PRZYKLAD.xlsx", "Zestawienie_wrzesien", PRZYKLAD)
    zestawienie(HERE / "zestawienie_miesieczne_PODSUMOWANIE.xlsx", "Zestawienie_pazdziernik",
                m(PAZDZIERNIK_10, "październik 2026"))
    roczne(HERE / "zestawienie_roczne_2026.xlsx")

    t = HERE / "test-claude-code"
    zestawienie(t / "zestawienie_przykladowe.xlsx", "Zestawienie", m(WRZESIEN_7, "wrzesień 2026"))
    zestawienie(t / "zestawienie_wrzesien_dzialy.xlsx", "Zestawienie_wrzesien", m(WRZESIEN_8, "wrzesień 2026"))
    zestawienie(t / "zestawienie_pazdziernik_dzialy.xlsx", "Zestawienie_pazdziernik",
                m(PAZDZIERNIK_8, "październik 2026"))
    zestawienie(t / "zestawienie_pazdziernik_PODSUMOWANIE.xlsx", "Zestawienie_pazdziernik",
                m(PAZDZIERNIK_10, "październik 2026"))
    zestawienie(t / "archiwum" / "zestawienie_sierpien.xlsx", "Zestawienie_sierpien",
                m(SIERPIEN_8, "sierpień 2026"))
    zestawienie(t / "archiwum" / "zal_3_korekta.xlsx", "Korekta", m(KOREKTA_LIPIEC, "lipiec 2026"))
    (t / "notatka_do_zestawienia.txt").write_text(
        "Notatka do zestawień miesięcznych (DANE FIKCYJNE – materiał szkoleniowy WiK Opole)\n\n"
        "1. Zestawienia za wrzesień i październik 2026 leżą w folderze głównym.\n"
        "2. Starsze miesiące (lipiec, sierpień) są w folderze archiwum.\n"
        "3. Plik zal_3_korekta.xlsx to korekta z lipca – tylko 5 działów.\n"
        "4. Wszystkie kwoty w PLN. Kolumny: Dział, Kwota planowana, Kwota wykonana, Miesiąc.\n",
        encoding="utf-8")

    print("Zapisano pliki w", HERE)
    print("\nKLUCZ")
    print("PRZYKLAD (8 działów, wrzesień): 3 błędy – Miesiąc '2026-09' (Obsługa Klienta), "
          "'09.2026' (Inwestycje), pusty (Oczyszczalnia).")
    over = [(d, w - p) for d, p, w in PAZDZIERNIK_10 if w > p]
    print(f"PODSUMOWANIE (10 działów, październik): {len(over)} z 10 ponad plan:")
    for d, x in sorted(over, key=lambda t: -t[1]):
        print(f"   {d}: +{x:,}".replace(",", " "))
    plan = sum(r[2] for r in ROCZNE)
    wyk = sum(sum(r[3]) for r in ROCZNE)
    progn = wyk / 8 * 12
    print(f"ROCZNE: plan {plan:,} | wykonanie I–VIII {wyk:,} ({wyk/plan:.1%}) | "
          f"prognoza {progn:,.0f} ({progn/plan-1:+.1%})".replace(",", " "))
    for kod, nazwa, pl, mies in ROCZNE:
        pr = sum(mies) / 8 * 12
        print(f"   {kod} {nazwa:22} prognoza {pr:>13,.0f}  odchylenie {pr-pl:>+12,.0f}".replace(",", " "))


if __name__ == "__main__":
    main()
