"""Parser raportu UNISOFT 'W04a. Zestawienie sprzedaży wg grup - cena netto' (pdftotext -layout).

Zwraca rekordy na poziomie ceny jednostkowej:
asortyment, okres (rok, miesiac), gmina, grupa taryfy, ilosc, cena, netto, vat, brutto
oraz sumy kontrolne z wierszy nadrzędnych (okres / gmina / grupa / Razem asortyment).
"""
import re
import subprocess
import sys

MIESIACE = {
    "styczeń": 1, "luty": 2, "marzec": 3, "kwiecień": 4, "maj": 5, "czerwiec": 6,
    "lipiec": 7, "sierpień": 8, "wrzesień": 9, "październik": 10, "listopad": 11, "grudzień": 12,
}
ASORTYMENTY = {
    "odprowadzeniewódopadowych": "Odprowadzenie wód opadowych",
    "odprowadzenieścieków": "Odprowadzenie ścieków",
    "dostarczeniewody": "Dostarczenie wody",
    "abonamentwoda": "Abonament woda",
    "abonamentścieki": "Abonament ścieki",
}
NUM = r"-?\d{1,3}(?: \d{3})*(?:,\d+)?"
NUM_RE = re.compile(NUM)


def squash(s):
    return re.sub(r"\s+", "", s).lower()


def to_float(s):
    return float(s.replace(" ", "").replace(",", "."))


def split_line(line):
    """Dzieli wiersz na etykietę i listę liczb (kolumny rozdzielone >=2 spacjami)."""
    parts = [p for p in re.split(r"\s{2,}", line.strip()) if p]
    nums = []
    # kolumny bywają sklejone pojedynczą spacją ("-273 011,0 0,26852") – rozdzielamy regexem
    while parts and re.fullmatch(r"[-\d ,]+", parts[-1]) and re.search(r"\d", parts[-1]):
        nums = NUM_RE.findall(parts.pop()) + nums
    label = " ".join(parts)
    return label, nums


def clean_label(label):
    """Usuwa artefakty pdftotext (słowa porozbijane spacjami)."""
    fixes = {
        "indyw idualni": "indywidualni", "Turaw a": "Turawa", "w iejska": "wiejska",
        "miejsko-w iejska": "miejsko-wiejska", "Deszczów ka": "Deszczówka",
        "Prószkow ska": "Prószkowska", "Jaśkow ice": "Jaśkowice",
    }
    for a, b in fixes.items():
        label = label.replace(a, b)
    return re.sub(r"\s+", " ", label).strip()


def parse(pdf_path):
    txt = subprocess.run(["pdftotext", "-layout", pdf_path, "-"], capture_output=True,
                         text=True, check=True).stdout
    recs, checks, problems = [], [], []
    asort = okres = gmina = grupa = None
    in_header = False
    for ln, line in enumerate(txt.splitlines(), 1):
        if not line.strip():
            continue
        sq = squash(line)
        # nagłówki stron / stopki
        if sq.startswith("wikopole") or sq.startswith("ul.oleska") or sq.startswith("45-222") \
                or sq.startswith("raportwyemitowany") or sq.startswith("cenanetto'") \
                or sq.startswith("cena") or sq.startswith("netto") or sq.startswith("lblgrupa"):
            continue
        hit = next((v for k, v in ASORTYMENTY.items() if sq.startswith(k)), None)
        if hit:
            if hit != asort:
                asort, okres, gmina, grupa = hit, None, None, None
            continue
        m = re.match(r"razem(.*?)(-?\d.*)$", sq)
        if sq.startswith("razem") and not sq.startswith("razemsprzedaż"):
            name = next((v for k, v in ASORTYMENTY.items() if sq[5:].startswith(k)), None)
            label, nums = split_line(line)
            checks.append(("RAZEM", name, None, None, None, [to_float(n) for n in nums], ln))
            continue
        if sq.startswith("razemsprzedaż") or sq.startswith("koniec") or sq.startswith("liczbapozycji") \
                or sq.startswith("wydrukował") or asort is None:
            continue
        label, nums = split_line(line)
        label = clean_label(label)
        lsq = squash(label)
        mo = re.fullmatch(r"([a-ząćęłńóśźż]+)(\d{4})", lsq)
        if mo and mo.group(1) in MIESIACE:
            okres = (int(mo.group(2)), MIESIACE[mo.group(1)])
            gmina = grupa = None
            checks.append(("OKRES", asort, okres, None, None, [to_float(n) for n in nums], ln))
            continue
        indent = len(line) - len(line.lstrip())
        if "gm." in label or "miasto" in label or (label == "<PUSTE>" and indent < 13):
            gmina, grupa = label, None
            checks.append(("GMINA", asort, okres, gmina, None, [to_float(n) for n in nums], ln))
            continue
        if len(nums) == 4:
            grupa = label
            checks.append(("GRUPA", asort, okres, gmina, grupa, [to_float(n) for n in nums], ln))
            continue
        if len(nums) == 5:
            q, c, n, v, b = (to_float(x) for x in nums)
            recs.append(dict(asortyment=asort, rok=okres[0], miesiac=okres[1], gmina=gmina,
                             grupa=grupa, ilosc=q, cena=c, netto=n, vat=v, brutto=b, linia=ln))
            continue
        problems.append((ln, line))
    return recs, checks, problems


if __name__ == "__main__":
    recs, checks, problems = parse(sys.argv[1])
    print(len(recs), "rekordów;", len(checks), "sum kontrolnych;", len(problems), "nierozpoznanych")
    for p in problems[:40]:
        print(p)
