"""Uzgodnienie rekordów cenowych z sumami pośrednimi raportu (okres/gmina/grupa/Razem)."""
import sys
from collections import defaultdict
from parse_sprzedaz import parse


def kontrola(pdf):
    recs, checks, problems = parse(pdf)
    agg = defaultdict(lambda: [0.0, 0.0, 0.0, 0.0])
    for r in recs:
        okres = (r["rok"], r["miesiac"])
        keys = [("RAZEM", r["asortyment"], None, None, None),
                ("OKRES", r["asortyment"], okres, None, None),
                ("GMINA", r["asortyment"], okres, r["gmina"], None),
                ("GRUPA", r["asortyment"], okres, r["gmina"], r["grupa"])]
        for k in keys:
            a = agg[k]
            a[0] += r["ilosc"]; a[1] += r["netto"]; a[2] += r["vat"]; a[3] += r["brutto"]
    bledy = []
    # sumy GRUPA mogą wystąpić 2x dla tego samego klucza (powtórzony nagłówek po zmianie strony) – deduplikujemy
    seen = set()
    for typ, asort, okres, gmina, grupa, nums, ln in checks:
        k = (typ, asort, okres, gmina, grupa)
        if k in seen:
            continue
        seen.add(k)
        if typ == "RAZEM" and len(nums) != 4:
            bledy.append((ln, k, "RAZEM sklejone kolumny", nums)); continue
        got = agg.get(k)
        if got is None:
            bledy.append((ln, k, "brak rekordów", nums)); continue
        if len(nums) != 4 or any(abs(a - b) > 0.02 for a, b in zip(nums, got)):
            bledy.append((ln, k, [round(x, 2) for x in got], nums))
    # kontrola wierszy: ilość × cena ≈ netto
    arytm = [r for r in recs if abs(r["ilosc"] * r["cena"] - r["netto"]) > max(1.0, abs(r["netto"]) * 0.01)]
    return recs, checks, problems, bledy, arytm


if __name__ == "__main__":
    recs, checks, problems, bledy, arytm = kontrola(sys.argv[1])
    print(f"rekordy {len(recs)}, sumy {len(checks)}, nierozpoznane {len(problems)}, niezgodne sumy {len(bledy)}, ilość×cena≠netto {len(arytm)}")
    for p in problems: print("NIEROZP", p)
    for b in bledy[:30]: print("SUMA", b)
    for r in arytm[:15]: print("ARYTM", r)
