"""Generuje fikcyjne dokumenty PDF do analizy przez asystenta (Gem) — dane szkoleniowe.

Uruchomienie:  python generuj_pdf.py
Wynik:         dane-do-testow/pdf/*.pdf
Wymaga:        reportlab, czcionka Arial (Windows: C:/Windows/Fonts).
"""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

FONTY = Path("C:/Windows/Fonts")
pdfmetrics.registerFont(TTFont("Arial", str(FONTY / "arial.ttf")))
pdfmetrics.registerFont(TTFont("Arial-B", str(FONTY / "arialbd.ttf")))

WYJ = Path(__file__).parent / "dane-do-testow" / "pdf"
WYJ.mkdir(parents=True, exist_ok=True)

ZW = ParagraphStyle("zw", fontName="Arial", fontSize=10, leading=14)
MALY = ParagraphStyle("maly", parent=ZW, fontSize=8, leading=10, textColor=colors.grey)
TYT = ParagraphStyle("tyt", parent=ZW, fontName="Arial-B", fontSize=14, leading=18, alignment=TA_CENTER)
POD = ParagraphStyle("pod", parent=ZW, fontName="Arial-B", fontSize=11, leading=15, spaceBefore=6)
PRAWO = ParagraphStyle("prawo", parent=ZW, alignment=TA_RIGHT)
GRANAT = colors.HexColor("#0B3C5D")


def stopka(c, doc):
    c.saveState()
    c.setFont("Arial", 7)
    c.setFillColor(colors.grey)
    c.drawCentredString(A4[0] / 2, 10 * mm,
                        "DOKUMENT FIKCYJNY — MATERIAŁ SZKOLENIOWY. Nazwy, osoby i kwoty są wymyślone.")
    c.drawRightString(A4[0] - 18 * mm, 10 * mm, f"str. {doc.page}")
    c.restoreState()


def tabela(dane, szer, naglowek=True, prawo_od=None):
    wiersze = [[Paragraph(str(k), ZW) for k in w] for w in dane]
    t = Table(wiersze, colWidths=[s * mm for s in szer], repeatRows=1 if naglowek else 0)
    styl = [("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
            ("VALIGN", (0, 0), (-1, -1), "TOP")]
    if naglowek:
        styl += [("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#DCE9F2"))]
    if prawo_od is not None:
        for w in wiersze:
            for p in w[prawo_od:]:
                p.style = PRAWO
    t.setStyle(TableStyle(styl))
    return t


def zapisz(nazwa, elementy):
    doc = SimpleDocTemplate(str(WYJ / nazwa), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                            topMargin=16 * mm, bottomMargin=18 * mm, title=nazwa)
    doc.build(elementy, onFirstPage=stopka, onLaterPages=stopka)
    print("zapisano", WYJ / nazwa)


# 1. Faktura za usługi księgowe — grudzień 2026 (z dodatkową pozycją)
zapisz("faktura-FV-12-2026-015-bilans.pdf", [
    tabela([["<b>Biuro Rachunkowe „Bilans” Sp. z o.o.</b><br/>ul. Księgowa 5, 45-000 Opole<br/>"
             "NIP 000-000-00-00", "<b>FAKTURA VAT nr FV/12/2026/015</b><br/>Data wystawienia: 14.12.2026"
             "<br/>Data sprzedaży: 14.12.2026"]], [87, 87], naglowek=False),
    Spacer(1, 6 * mm),
    tabela([["<b>Nabywca</b>", "WiK Opole — Dział 410 Administracja (dane szkoleniowe)<br/>NIP 111-111-11-11"]],
           [30, 144], naglowek=False),
    Spacer(1, 6 * mm),
    tabela([["Lp.", "Nazwa usługi", "Ilość", "Cena netto", "Wartość netto", "VAT", "Kwota VAT", "Brutto"],
            ["1", "Usługi księgowe — grudzień 2026 (umowa nr 3/2024)", "1", "6 500,00", "6 500,00", "23 %",
             "1 495,00", "7 995,00"],
            ["2", "Sporządzenie sprawozdania finansowego za 2026 — I rata (zgodnie z aneksem nr 2)", "1",
             "2 000,00", "2 000,00", "23 %", "460,00", "2 460,00"],
            ["", "<b>RAZEM</b>", "", "", "<b>8 500,00</b>", "", "<b>1 955,00</b>", "<b>10 455,00</b>"]],
           [9, 55, 12, 20, 22, 12, 20, 24], prawo_od=2),
    Spacer(1, 6 * mm),
    Paragraph("Do zapłaty: <b>10 455,00 zł</b> (słownie: dziesięć tysięcy czterysta pięćdziesiąt pięć 00/100)", ZW),
    Paragraph("Sposób płatności: przelew. <b>Termin płatności: 10.01.2027</b>", ZW),
    Paragraph("Rachunek: 00 0000 0000 0000 0000 0000 0000 (numer fikcyjny)", ZW),
    Spacer(1, 4 * mm),
    Paragraph("Uwaga: od 1.01.2027 obowiązują stawki i terminy płatności z aneksu nr 2 do umowy.", ZW),
])

# 2. Aneks do umowy o usługi księgowe
zapisz("aneks-2-umowa-uslugi-ksiegowe.pdf", [
    Paragraph("ANEKS NR 2", TYT),
    Paragraph("do umowy nr 3/2024 o świadczenie usług księgowych z dnia 2.01.2024", ParagraphStyle(
        "s", parent=ZW, alignment=TA_CENTER)),
    Spacer(1, 6 * mm),
    Paragraph("zawarty 1.12.2026 w Opolu pomiędzy <b>WiK Opole</b> (Zamawiający, dane szkoleniowe), "
              "reprezentowaną przez Prezesa Zarządu, a <b>Biurem Rachunkowym „Bilans” Sp. z o.o.</b> "
              "(Wykonawca).", ZW),
    Paragraph("§ 1. Wynagrodzenie", POD),
    Paragraph("1. Od 1 stycznia 2027 r. miesięczne wynagrodzenie Wykonawcy wynosi <b>6 890,00 zł netto</b> "
              "(dotychczas 6 500,00 zł netto) powiększone o podatek VAT według obowiązującej stawki.", ZW),
    Paragraph("2. Zmiana wynika z waloryzacji o wskaźnik 6 % uzgodniony przez Strony.", ZW),
    Paragraph("§ 2. Termin płatności", POD),
    Paragraph("1. Od faktur wystawionych za styczeń 2027 r. termin płatności wynosi <b>14. dzień miesiąca</b> "
              "następującego po miesiącu, za który wystawiono fakturę (dotychczas 10. dzień miesiąca).", ZW),
    Paragraph("2. Faktura za grudzień 2026 r. jest płatna na dotychczasowych zasadach.", ZW),
    Paragraph("§ 3. Sprawozdanie finansowe", POD),
    Paragraph("1. Wykonawca sporządzi sprawozdanie finansowe za rok 2026 za wynagrodzeniem "
              "<b>4 500,00 zł netto</b>, płatnym w dwóch ratach:", ZW),
    tabela([["Rata", "Kwota netto", "Termin wystawienia faktury"],
            ["I", "2 000,00 zł", "grudzień 2026"],
            ["II", "2 500,00 zł", "po złożeniu sprawozdania, nie później niż 31.03.2027"]], [20, 40, 114]),
    Paragraph("§ 4. Okres wypowiedzenia", POD),
    Paragraph("Okres wypowiedzenia umowy wydłuża się z 1 miesiąca do <b>3 miesięcy</b> ze skutkiem na koniec "
              "miesiąca kalendarzowego.", ZW),
    Paragraph("§ 5. Postanowienia końcowe", POD),
    Paragraph("Pozostałe postanowienia umowy nie ulegają zmianie. Aneks sporządzono w dwóch jednobrzmiących "
              "egzemplarzach.", ZW),
    Spacer(1, 14 * mm),
    tabela([["Zamawiający", "Wykonawca"], ["(podpis)", "(podpis)"]], [87, 87], naglowek=False),
])

# 3. Zarządzenie Prezesa — organizacja pracy w okresie świąteczno-noworocznym
zapisz("zarzadzenie-27-2026-okres-swiateczny.pdf", [
    Paragraph("ZARZĄDZENIE NR 27/2026", TYT),
    Paragraph("Prezesa Zarządu WiK Opole (dane szkoleniowe) z dnia 1.12.2026<br/>"
              "w sprawie organizacji pracy w okresie świąteczno-noworocznym", ParagraphStyle(
                  "s2", parent=ZW, alignment=TA_CENTER)),
    Spacer(1, 6 * mm),
    Paragraph("§ 1", POD),
    Paragraph("W związku z przypadającym w sobotę świętem 26 grudnia 2026 r. ustalam dla pracowników "
              "zatrudnionych w systemie podstawowym <b>dzień wolny od pracy w czwartek 31 grudnia 2026 r.</b>", ZW),
    Paragraph("§ 2", POD),
    Paragraph("W okresie od 28 do 30 grudnia 2026 r. jednostki pracują w następujących godzinach:", ZW),
    tabela([["Jednostka", "28.12 (pon.)", "29.12 (wt.)", "30.12 (śr.)", "31.12 (czw.)"],
            ["Biura administracji", "7:00–15:00", "7:00–15:00", "7:00–15:00", "nieczynne"],
            ["Biuro Obsługi Klienta", "<b>7:00–15:00</b>", "7:00–15:00", "7:00–15:00", "nieczynne"],
            ["Kasa", "7:30–14:30", "7:30–14:30", "<b>nieczynna</b>", "nieczynna"],
            ["Laboratorium — przyjmowanie próbek", "7:00–13:00", "7:00–13:00", "<b>nie przyjmuje</b>",
             "nieczynne"],
            ["Dyspozytornia 994", "całą dobę", "całą dobę", "całą dobę", "całą dobę"]],
           [52, 31, 31, 31, 29]),
    Paragraph("§ 3", POD),
    Paragraph("1. Sekretariat Zarządu przyjmuje pisma do 30 grudnia 2026 r. do godz. 12:00. "
              "Pisma złożone później zostaną zarejestrowane 4 stycznia 2027 r.", ZW),
    Paragraph("2. Dział Finansowo-Księgowy realizuje ostatnie przelewy w 2026 r. w dniu "
              "<b>29 grudnia 2026 r.</b> Faktury do zapłaty w tym roku należy przekazać "
              "do 28 grudnia 2026 r. do godz. 12:00.", ZW),
    Paragraph("§ 4", POD),
    Paragraph("Kierownicy jednostek zapewnią dyżury telefoniczne zgodnie z odrębnym grafikiem "
              "oraz poinformują pracowników o treści zarządzenia.", ZW),
    Paragraph("§ 5", POD),
    Paragraph("Zarządzenie wchodzi w życie z dniem podpisania.", ZW),
    Spacer(1, 12 * mm),
    Paragraph("Prezes Zarządu<br/>(podpis)", PRAWO),
])

# 4. Protokół z narady kierowników
zadania = [
    ["Lp.", "Zadanie", "Odpowiada", "Termin"],
    ["1", "Przygotować harmonogram remontów sieci wodociągowej na 2027 r.", "K. Dudek (120)", "15.01.2027"],
    ["2", "Opublikować komunikat o godzinach pracy BOK w okresie świątecznym (strona, Facebook)",
     "M. Król (310)", "21.12.2026"],
    ["3", "Przekazać do Działu 310 projekt grafiki do komunikatu o godzinach BOK, zgodny z zarządzeniem nr 27/2026",
     "K. Wiśniewska (410)", "18.12.2026"],
    ["4", "Przegląd umów z dostawcami kończących się w I kwartale 2027 r. — lista z rekomendacją: przedłużyć / "
          "zapytanie ofertowe", "K. Wiśniewska (410)", "30.12.2026"],
    ["5", "Informacja o wykonaniu budżetu Działu 410 za 2026 r. z prognozą i wnioskami na 2027 r. — do Prezesa",
     "K. Wiśniewska (410)", "8.01.2027"],
    ["6", "Uzgodnić z Kadrami termin szkolenia z AI dla kierowników (obowiązek kompetencji AI, AI Act)",
     "K. Wiśniewska (410) z M. Jabłońską", "29.01.2027"],
    ["7", "Raport z badań jakości wody za IV kwartał", "A. Szymańska (420)", "20.01.2027"],
    ["8", "Zestawienie zużycia paliwa i przeglądów pojazdów za 2026 r.", "G. Baran (320)", "15.01.2027"],
]
zapisz("protokol-narada-kierownikow-2026-12-09.pdf", [
    Paragraph("PROTOKÓŁ Z NARADY KIEROWNIKÓW", TYT),
    Paragraph("WiK Opole (dane szkoleniowe), 9 grudnia 2026 r., godz. 10:00–11:30, sala konferencyjna",
              ParagraphStyle("s3", parent=ZW, alignment=TA_CENTER)),
    Spacer(1, 5 * mm),
    Paragraph("<b>Prowadzący:</b> Marek Zieliński, Prezes Zarządu. <b>Protokołowała:</b> Ewa Kowalczyk.", ZW),
    Paragraph("<b>Obecni:</b> T. Lewandowski, B. Kamińska, P. Mazur (110), K. Dudek (120), A. Pawlak (210), "
              "R. Sikora (220), M. Król (310), G. Baran (320), K. Wiśniewska (410), A. Szymańska (420).", ZW),
    Paragraph("Ustalenia", POD),
    Paragraph("1. <b>Budżet 2026.</b> Wiceprezes B. Kamińska poinformowała, że po listopadzie koszty spółki "
              "są poniżej planu, ale w trzech działach widać ryzyko przekroczenia. Kierownicy tych działów "
              "przygotują wyjaśnienia. Termin złożenia projektów budżetów działów na 2027 r. przesunięto "
              "na <b>31.12.2026</b>.", ZW),
    Paragraph("2. <b>Okres świąteczny.</b> Omówiono zarządzenie nr 27/2026. Dział 310 opublikuje komunikat "
              "dla mieszkańców; grafikę przygotuje Dział 410.", ZW),
    Paragraph("3. <b>Umowy z dostawcami.</b> Aneks z biurem rachunkowym podpisany 1.12.2026 (wzrost "
              "wynagrodzenia o 6 %). Prezes poprosił o przegląd pozostałych umów kończących się w I kwartale.", ZW),
    Paragraph("4. <b>Sztuczna inteligencja.</b> Prezes przypomniał o obowiązku zapewnienia kompetencji AI "
              "pracowników. Pracownicy nie wklejają do ogólnodostępnych narzędzi AI danych osobowych klientów "
              "ani danych o sieci i SCADA; dozwolone jest firmowe konto Google Workspace.", ZW),
    Paragraph("5. <b>Remonty 2027.</b> Dział 120 przedstawi harmonogram; komunikaty o remontach będą "
              "przygotowywane według jednolitych motywów graficznych.", ZW),
    Paragraph("Zadania", POD),
    tabela(zadania, [11, 93, 40, 30]),
    Spacer(1, 4 * mm),
    Paragraph("Następna narada: <b>13 stycznia 2027 r., godz. 10:00</b>.", ZW),
    Spacer(1, 8 * mm),
    Paragraph("Protokołowała: Ewa Kowalczyk", PRAWO),
])
