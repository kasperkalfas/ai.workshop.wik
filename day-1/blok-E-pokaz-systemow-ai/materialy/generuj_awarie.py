"""Generuje fikcyjny rejestr awarii sieci wodociągowej (styczeń–listopad 2026)
i wypisuje klucz odpowiedzi do pytania kontrolnego z pokazu.

Uruchomienie:  python generuj_awarie.py
Wynik:         awarie_2026.csv w tym samym folderze

Wszystkie dane są wymyślone. Strefy, ulice i liczby nie opisują prawdziwej sieci.
"""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(2026)

STREFY = ["Północ", "Południe", "Wschód", "Zachód", "Centrum"]
WAGI_STREF = [3, 2, 2, 2, 1]
ULICE = {
    "Północ": ["Lipowa", "Klonowa", "Polna", "Leśna"],
    "Południe": ["Słoneczna", "Ogrodowa", "Kwiatowa"],
    "Wschód": ["Kolejowa", "Fabryczna", "Torowa"],
    "Zachód": ["Brzozowa", "Wiejska", "Łąkowa"],
    "Centrum": ["Rynek", "Szkolna", "Kościelna"],
}
TYPY = [("rura magistralna", 1), ("rura rozdzielcza", 5), ("przyłącze", 6), ("zasuwa", 2), ("hydrant", 2)]
MATERIALY = {"żeliwo szare": 5, "stal": 3, "PE": 3, "PVC": 2, "azbestocement": 1}
SREDNICE = {"rura magistralna": [300, 400, 500], "rura rozdzielcza": [100, 150, 200],
            "przyłącze": [32, 40, 50], "zasuwa": [100, 150, 200], "hydrant": [80, 100]}

# Zima = więcej awarii (mróz), lato = mniej
AWARII_W_MIESIACU = {1: 16, 2: 14, 3: 11, 4: 9, 5: 7, 6: 6, 7: 6, 8: 7, 9: 8, 10: 10, 11: 12}


def wybierz(slownik_wag):
    klucze = list(slownik_wag)
    return random.choices(klucze, weights=list(slownik_wag.values()))[0]


wiersze = []
nr = 1
for miesiac, ile in AWARII_W_MIESIACU.items():
    for _ in range(ile):
        dzien = random.randint(1, 28)
        d = date(2026, miesiac, dzien)
        strefa = random.choices(STREFY, weights=WAGI_STREF)[0]
        typ = random.choices([t for t, _ in TYPY], weights=[w for _, w in TYPY])[0]
        material = wybierz(MATERIALY)
        srednica = random.choice(SREDNICE[typ])
        bazowy_czas = {"rura magistralna": 10, "rura rozdzielcza": 5, "przyłącze": 3,
                       "zasuwa": 4, "hydrant": 2}[typ]
        czas = round(max(1.0, random.gauss(bazowy_czas, bazowy_czas * 0.3)), 1)
        odbiorcy = {"rura magistralna": random.randint(800, 3500),
                    "rura rozdzielcza": random.randint(50, 600),
                    "przyłącze": random.randint(1, 12),
                    "zasuwa": random.randint(20, 300),
                    "hydrant": 0}[typ]
        wiersze.append({
            "id": f"AW-2026-{nr:03d}",
            "data": d.isoformat(),
            "strefa": strefa,
            "ulica": "ul. " + random.choice(ULICE[strefa]),
            "typ": typ,
            "material": material,
            "srednica_mm": srednica,
            "czas_naprawy_h": czas,
            "odbiorcy_bez_wody": odbiorcy,
        })
        nr += 1

wiersze.sort(key=lambda w: w["data"])
for i, w in enumerate(wiersze, start=1):
    w["id"] = f"AW-2026-{i:03d}"

plik = Path(__file__).with_name("awarie_2026.csv")
with plik.open("w", newline="", encoding="utf-8-sig") as f:
    pisz = csv.DictWriter(f, fieldnames=list(wiersze[0]), delimiter=";")
    pisz.writeheader()
    pisz.writerows(wiersze)

# ---- Klucz odpowiedzi -------------------------------------------------------
polnoc_marzec = [w for w in wiersze if w["strefa"] == "Północ" and w["data"].startswith("2026-03")]
sredni = sum(w["czas_naprawy_h"] for w in polnoc_marzec) / len(polnoc_marzec)
print(f"Zapisano {len(wiersze)} awarii do {plik.name}")
print()
print("KLUCZ - pytanie kontrolne:")
print(f"  Strefa Północ, marzec 2026: liczba awarii {len(polnoc_marzec)}, "
      f"średni czas naprawy {sredni:.1f} h".replace(".", ","))
print()
print("Awarie wg strefy (cały okres):")
for s in STREFY:
    n = sum(1 for w in wiersze if w["strefa"] == s)
    print(f"  {s:8} {n}")
print()
print("Awarie wg materiału:")
for m in MATERIALY:
    n = sum(1 for w in wiersze if w["material"] == m)
    print(f"  {m:14} {n}")
maks = max(wiersze, key=lambda w: w["odbiorcy_bez_wody"])
print()
print(f"Największa awaria: {maks['id']} {maks['data']} {maks['strefa']} {maks['ulica']}, "
      f"{maks['typ']}, {maks['odbiorcy_bez_wody']} odbiorców bez wody")
