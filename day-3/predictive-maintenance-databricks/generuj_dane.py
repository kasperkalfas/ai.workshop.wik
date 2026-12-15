"""Generuje fikcyjne dane do pokazu „Przewidywanie awarii pomp WiK” (Dzień 3).

Uruchomienie:  python generuj_dane.py
Wynik:         pliki CSV (separator ;, UTF-8) w folderze dane/pompy/<system>/ i klucz na ekranie

Systemy:
  ewidencja  - obiekty pompowe (26: 20 przepompowni ścieków, 6 pompowni wody) i pompy (52)
  gis        - położenie obiektów (przybliżone punkty w Opolu, ulice fikcyjne jak w hurtowni wik_demo)
  scada      - eksport godzinowy z archiwum SCADA, jeden plik na miesiąc, I 2025 – XI 2026
  utrzymanie - przeglądy okresowe i awarie pomp z przyczyną i kosztem

Przed każdą awarią w danych SCADA jest ślad (zapchanie: rośnie prąd, spada przepływ;
łożysko: rosną drgania i temperatura; uszczelnienie: rośnie liczba załączeń; silnik: prąd
i temperatura). Są też epizody fałszywych alarmów (chwilowe zanieczyszczenie po deszczu,
które samo mija) i zwykłe błędy z prawdziwych systemów: dziury w danych, zamrożony czujnik,
wartość -9999 przy błędzie czujnika, zdublowana godzina przy zmianie czasu.

Stan danych: 30.11.2026, 23:00. Ziarno losowania stałe, więc wynik jest zawsze ten sam.
Wszystkie dane są wymyślone; nazwy producentów też.
"""
import csv
import math
import random
import sys
from collections import defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
random.seed(20261130)
HERE = Path(__file__).resolve().parent
OUT = HERE / "dane" / "pompy"
START = datetime(2025, 1, 1)
KONIEC = datetime(2026, 11, 30, 23)
DZIS = date(2026, 11, 30)

# Te same fikcyjne ulice i punkty co na mapie w hurtowni wik_demo (dashboard „WiK – Awarie sieci”)
WSP_ULIC = {
    "Centrum": {"ul. Rynek": (50.6686, 17.9226), "ul. Szkolna": (50.6702, 17.9262), "ul. Kościelna": (50.6670, 17.9198)},
    "Północ": {"ul. Klonowa": (50.6905, 17.9180), "ul. Leśna": (50.6965, 17.9320), "ul. Lipowa": (50.6850, 17.9295),
               "ul. Polna": (50.7015, 17.9150)},
    "Południe": {"ul. Kwiatowa": (50.6480, 17.9150), "ul. Ogrodowa": (50.6420, 17.9330), "ul. Słoneczna": (50.6375, 17.9040)},
    "Wschód": {"ul. Fabryczna": (50.6650, 17.9650), "ul. Kolejowa": (50.6595, 17.9500), "ul. Torowa": (50.6710, 17.9760)},
    "Zachód": {"ul. Brzozowa": (50.6720, 17.8850), "ul. Łąkowa": (50.6600, 17.8950), "ul. Wiejska": (50.6825, 17.8700)},
}
PRODUCENCI = ["Hydropol", "Aquatec", "Pompex", "Nordpump"]

# ---------------------------------------------------------------------------
# 1. Obiekty i pompy
# ---------------------------------------------------------------------------
# (id, typ, strefa, ulica); PS-07 Północ ul. Lipowa to bohater historii (awaria 15.11.2026)
OBIEKTY_DEF = [
    ("PS-01", "S", "Centrum", "ul. Rynek"), ("PS-02", "S", "Centrum", "ul. Kościelna"),
    ("PS-03", "S", "Północ", "ul. Klonowa"), ("PS-04", "S", "Północ", "ul. Leśna"),
    ("PS-05", "S", "Północ", "ul. Polna"), ("PS-06", "S", "Południe", "ul. Kwiatowa"),
    ("PS-07", "S", "Północ", "ul. Lipowa"), ("PS-08", "S", "Południe", "ul. Ogrodowa"),
    ("PS-09", "S", "Południe", "ul. Słoneczna"), ("PS-10", "S", "Wschód", "ul. Fabryczna"),
    ("PS-11", "S", "Wschód", "ul. Kolejowa"), ("PS-12", "S", "Wschód", "ul. Torowa"),
    ("PS-13", "S", "Zachód", "ul. Brzozowa"), ("PS-14", "S", "Zachód", "ul. Łąkowa"),
    ("PS-15", "S", "Zachód", "ul. Wiejska"), ("PS-16", "S", "Centrum", "ul. Szkolna"),
    ("PS-17", "S", "Północ", "ul. Klonowa"), ("PS-18", "S", "Południe", "ul. Kwiatowa"),
    ("PS-19", "S", "Wschód", "ul. Kolejowa"), ("PS-20", "S", "Zachód", "ul. Łąkowa"),
    ("PW-01", "W", "Centrum", "ul. Szkolna"), ("PW-02", "W", "Północ", "ul. Polna"),
    ("PW-03", "W", "Południe", "ul. Słoneczna"), ("PW-04", "W", "Wschód", "ul. Torowa"),
    ("PW-05", "W", "Zachód", "ul. Wiejska"), ("PW-06", "W", "Północ", "ul. Leśna"),
]

obiekty, pompy = [], []
for oid, typ, strefa, ulica in OBIEKTY_DEF:
    la0, lo0 = WSP_ULIC[strefa][ulica]
    r = random.Random(oid)
    sciekowa = typ == "S"
    obiekty.append({
        "id_obiektu": oid,
        "nazwa": f"{'Przepompownia ścieków' if sciekowa else 'Pompownia wody'} {oid} {ulica}",
        "typ_obiektu": "przepompownia ścieków" if sciekowa else "pompownia wody",
        "strefa": strefa, "ulica": ulica,
        "lat": round(la0 + (r.random() - 0.5) * 0.006, 5), "lon": round(lo0 + (r.random() - 0.5) * 0.009, 5),
        "odbiorcy": r.randrange(600, 5200, 50) if sciekowa else r.randrange(4000, 18000, 100),
        "rok_uruchomienia": r.randint(1978, 2012),
        "czy_zbiornik_retencyjny": "tak" if r.random() < 0.3 else "nie",
    })
    for nr in (1, 2):
        moc = r.choice([7.5, 11, 15, 22, 30]) if sciekowa else r.choice([22, 30, 45, 55])
        q_nom = round(moc * (9 if sciekowa else 6.5) * r.uniform(0.9, 1.1))  # m³/h
        i_nom = round(moc * 1.9 * r.uniform(0.95, 1.05), 1)  # A przy 400 V
        pompy.append({
            "id_pompy": f"{oid}/{nr}", "id_obiektu": oid,
            "typ_pompy": "zatapialna do ścieków" if sciekowa else "odśrodkowa do wody",
            "producent": r.choice(PRODUCENCI), "moc_kw": moc, "przeplyw_nominalny_m3h": q_nom,
            "prad_nominalny_a": i_nom, "rok_montazu": r.randint(2006, 2023),
            "interwal_przegladu_dni": 182 if sciekowa else 365,
            "_sciekowa": sciekowa, "_drg0": r.uniform(1.8, 3.2), "_temp0": r.uniform(38, 46),
            "_godziny0": r.randint(5000, 40000),
        })
P = {p["id_pompy"]: p for p in pompy}

# ---------------------------------------------------------------------------
# 2. Awarie (z czasem trwania śladu w danych) i epizody bez awarii
# ---------------------------------------------------------------------------
# (pompa, data i godzina awarii, przyczyna, dni śladu przed awarią, dni naprawy)
AWARIE_DEF = [
    ("PS-04/1", "2025-01-19 03:10", "zapchanie", 16, 1), ("PS-11/2", "2025-02-08 14:20", "łożysko", 24, 4),
    ("PS-15/1", "2025-03-03 22:45", "zapchanie", 12, 1), ("PS-02/2", "2025-04-14 06:30", "uszczelnienie", 18, 3),
    ("PS-09/1", "2025-05-22 01:15", "zapchanie", 14, 1), ("PW-02/2", "2025-06-17 10:40", "łożysko", 28, 5),
    ("PS-17/2", "2025-07-09 23:50", "zapchanie", 10, 1), ("PS-13/1", "2025-08-12 04:05", "silnik", 8, 6),
    ("PS-06/2", "2025-09-02 19:30", "łożysko", 22, 4), ("PS-19/1", "2025-10-06 02:20", "zapchanie", 15, 1),
    ("PS-10/2", "2025-11-03 11:15", "uszczelnienie", 20, 3), ("PS-03/2", "2025-12-15 00:40", "zapchanie", 13, 1),
    ("PS-12/1", "2026-01-11 05:25", "zapchanie", 17, 1), ("PS-20/1", "2026-02-02 21:10", "łożysko", 26, 4),
    ("PS-05/2", "2026-02-27 03:35", "zapchanie", 11, 1), ("PS-14/2", "2026-03-24 08:50", "silnik", 7, 7),
    ("PS-01/1", "2026-04-19 23:15", "zapchanie", 14, 1), ("PS-08/2", "2026-05-13 15:00", "uszczelnienie", 19, 3),
    ("PS-18/1", "2026-06-08 02:55", "zapchanie", 12, 1), ("PW-05/1", "2026-06-30 09:20", "łożysko", 27, 5),
    ("PS-16/1", "2026-07-21 01:30", "zapchanie", 16, 1), ("PS-11/1", "2026-08-14 13:45", "łożysko", 23, 4),
    ("PS-04/2", "2026-09-05 22:10", "zapchanie", 13, 1), ("PS-15/2", "2026-09-28 04:40", "silnik", 9, 6),
    ("PS-09/2", "2026-10-12 07:15", "uszczelnienie", 18, 3), ("PS-13/2", "2026-10-30 00:50", "zapchanie", 6, 1),
    ("PS-07/1", "2026-11-15 02:40", "zapchanie", 21, 2), ("PS-19/2", "2026-11-24 20:25", "łożysko", 25, 4),
]
# Pompy, które 30.11.2026 mają rozwijającą się usterkę (awaria jeszcze nie nastąpiła):
# (pompa, przyczyna, dzień początku śladu)
TRWAJACE_DEF = [
    ("PS-12/2", "łożysko", "2026-11-08"), ("PS-03/1", "zapchanie", "2026-11-17"),
    ("PS-16/2", "uszczelnienie", "2026-11-14"), ("PW-04/1", "łożysko", "2026-11-19"),
]
# Epizody bez awarii: chwilowe zanieczyszczenie po ulewie, samo mija (źródło fałszywych alarmów)
EPIZODY_DEF = [
    ("PS-06/1", "2025-03-20", 5), ("PS-10/1", "2025-06-02", 4), ("PS-14/1", "2025-08-25", 6),
    ("PS-02/1", "2025-11-18", 5), ("PS-17/1", "2026-03-09", 4), ("PS-08/1", "2026-07-02", 6),
    ("PS-20/2", "2026-08-27", 5), ("PS-05/1", "2026-10-19", 4), ("PS-01/2", "2026-11-03", 5),
]

KOSZT = {  # (awaryjnie od, do; planowo od, do) w zł
    "zapchanie": (6000, 12000, 1500, 3000), "łożysko": (24000, 42000, 7000, 11000),
    "uszczelnienie": (11000, 18000, 3500, 6000), "silnik": (30000, 55000, 9000, 14000),
}
OPIS = {
    "zapchanie": "Wirnik zapchany szmatami i chusteczkami nawilżanymi; czyszczenie, wóz asenizacyjny",
    "łożysko": "Zatarte łożysko; demontaż pompy, wymiana łożysk i regeneracja wału",
    "uszczelnienie": "Nieszczelne uszczelnienie mechaniczne, woda w komorze olejowej; wymiana uszczelnienia",
    "silnik": "Przegrzanie i zwarcie uzwojenia silnika; przewinięcie silnika w zakładzie zewnętrznym",
}

awarie = []
slad = defaultdict(list)  # pompa -> [(start, koniec_śladu, przyczyna, nasilenie_końcowe)]
przestoj = defaultdict(list)  # pompa -> [(od, do)]
for i, (pid, kiedy, przyczyna, dni_sladu, dni_naprawy) in enumerate(AWARIE_DEF, 1):
    t = datetime.strptime(kiedy, "%Y-%m-%d %H:%M")
    r = random.Random(pid + kiedy)
    lo, hi, plo, phi = KOSZT[przyczyna]
    koszt = r.randrange(lo, hi, 100)
    nocna = t.hour >= 22 or t.hour < 6
    if pid == "PS-07/1":
        koszt, nocna = 18400, True
    przestoj_h = dni_naprawy * 24 - r.randint(0, 10)
    wylanie = pid in ("PS-07/1", "PS-12/1", "PS-15/1")
    awarie.append({
        "nr_awarii": f"AP-{t.year}-{i:03d}", "id_pompy": pid, "czas_awarii": t.strftime("%Y-%m-%d %H:%M"),
        "przyczyna": przyczyna, "opis": OPIS[przyczyna], "czas_przestoju_h": przestoj_h,
        "czy_wyjazd_nocny": "tak" if nocna else "nie",
        "czy_wylanie_sciekow": "tak" if wylanie else "nie",
        "koszt_naprawy_zl": koszt, "koszt_planowej_naprawy_szac_zl": r.randrange(plo, phi, 100),
        "zrodlo_informacji": "alarm SCADA",
    })
    slad[pid].append((t - timedelta(days=dni_sladu), t, przyczyna, 1.0))
    przestoj[pid].append((t, t + timedelta(hours=przestoj_h)))
for pid, przyczyna, od in TRWAJACE_DEF:
    t0 = datetime.strptime(od, "%Y-%m-%d")
    # usterka rozwija się: jakby awaria miała nastąpić za kilka–kilkanaście dni
    dni = {"łożysko": 26, "zapchanie": 18, "uszczelnienie": 22}[przyczyna]
    slad[pid].append((t0, t0 + timedelta(days=dni), przyczyna, 1.0))
for pid, od, dni in EPIZODY_DEF:
    t0 = datetime.strptime(od, "%Y-%m-%d")
    slad[pid].append((t0, t0 + timedelta(days=dni), "epizod", 0.55))


def nasilenie(pid, t):
    """Zwraca (przyczyna, x) — x od 0 (początek śladu) do 1 (chwila awarii)."""
    for s, k, przyczyna, maks in slad[pid]:
        if s <= t < k:
            x = (t - s) / (k - s)
            if przyczyna == "epizod":  # narasta i opada
                return przyczyna, maks * math.sin(math.pi * x)
            return przyczyna, maks * x ** 1.6
    return None, 0.0


def w_przestoju(pid, t):
    return any(a <= t < b for a, b in przestoj[pid])


# ---------------------------------------------------------------------------
# 3. Przeglądy okresowe
# ---------------------------------------------------------------------------
# Ostatni przegląd ustawiony tak, żeby 30.11.2026 część była po terminie, a część blisko terminu.
PO_TERMINIE = {"PS-12/2": 23, "PS-03/1": 9, "PS-18/2": 41, "PS-05/1": 15, "PS-20/2": 6, "PW-04/1": 34, "PS-14/1": 12}
WKROTCE = {"PS-07/2": 12, "PS-09/1": 20, "PS-01/1": 5, "PS-16/2": 26, "PS-11/2": 17, "PW-01/2": 8, "PS-02/1": 29,
           "PS-19/1": 22, "PW-06/1": 14}
przeglady = []
for p in pompy:
    pid, interwal = p["id_pompy"], p["interwal_przegladu_dni"]
    r = random.Random("przeglad" + pid)
    if pid in PO_TERMINIE:
        termin = DZIS - timedelta(days=PO_TERMINIE[pid])
    elif pid in WKROTCE:
        termin = DZIS + timedelta(days=WKROTCE[pid])
    else:
        termin = DZIS + timedelta(days=r.randint(31, interwal - 15))
    ostatni = termin - timedelta(days=interwal)
    d = ostatni
    lista = []
    while d >= date(2024, 7, 1):
        lista.append(d)
        d = d - timedelta(days=interwal + r.randint(-12, 12))
    for d in sorted(lista):
        przeglady.append({
            "nr_przegladu": "", "id_pompy": pid, "data_przegladu": d.isoformat(),
            "typ": "przegląd okresowy", "wynik": r.choices(["bez uwag", "drobne uwagi"], [0.8, 0.2])[0],
            "koszt_zl": r.randrange(600, 1400, 50) if p["_sciekowa"] else r.randrange(900, 1800, 50),
            "brygada": f"UR-{r.randint(1, 3)}",
        })
przeglady.sort(key=lambda x: (x["data_przegladu"], x["id_pompy"]))
for i, x in enumerate(przeglady, 1):
    x["nr_przegladu"] = f"PR-{x['data_przegladu'][:4]}-{i:04d}"

# ---------------------------------------------------------------------------
# 4. Pomiary SCADA (godzinowe)
# ---------------------------------------------------------------------------
# Deszcze: dni z ulewą (więcej ścieków); latem częściej
deszcz = {}
r = random.Random("deszcz")
d = START.date()
while d <= DZIS:
    szansa = 0.12 if d.month in (5, 6, 7, 8) else 0.06
    deszcz[d] = r.uniform(1.4, 2.4) if r.random() < szansa else 1.0
    d += timedelta(days=1)

PROFIL_DOBY = [0.45, 0.38, 0.33, 0.32, 0.36, 0.55, 0.95, 1.35, 1.40, 1.25, 1.10, 1.05,
               1.05, 1.00, 0.98, 1.00, 1.05, 1.15, 1.30, 1.35, 1.25, 1.05, 0.80, 0.60]

# Błędy danych
ZAMROZONY = ("PS-08/1", datetime(2026, 2, 10), datetime(2026, 2, 21))  # drgania stoją w miejscu
DZIURY = [("PS-15", datetime(2025, 9, 14, 6), 30), ("PW-03", datetime(2026, 4, 2, 11), 18),
          ("PS-10", datetime(2026, 8, 20, 0), 52)]  # brak łączności z obiektem: (obiekt, od, godzin)
ZMIANY_CZASU = [datetime(2025, 10, 26, 2), datetime(2026, 10, 25, 2)]  # godzina zapisana dwa razy

POLA = ["czas", "id_obiektu", "id_pompy", "praca_min", "liczba_zalaczen", "prad_a", "przeplyw_m3h",
        "drgania_mm_s", "temp_lozysk_c"]
pliki = defaultdict(list)
godziny_pracy = defaultdict(float)
rng = random.Random("scada")
t = START
while t <= KONIEC:
    doba = t.date()
    sezon = 1 + 0.06 * math.sin((t.timetuple().tm_yday - 100) / 365 * 2 * math.pi)  # cieplej latem
    temp_otoczenia = 8 + 10 * math.sin((t.timetuple().tm_yday - 110) / 365 * 2 * math.pi)
    for o in obiekty:
        oid = o["id_obiektu"]
        if any(oid == ob and od <= t < od + timedelta(hours=h) for ob, od, h in DZIURY):
            continue
        ps = [P[f"{oid}/1"], P[f"{oid}/2"]]
        sciekowa = ps[0]["_sciekowa"]
        # zapotrzebowanie na pracę pomp w tej godzinie (minuty pracy jednej pompy łącznie)
        potrzeba = (34 if sciekowa else 40) * PROFIL_DOBY[t.hour] * (deszcz[doba] if sciekowa else sezon)
        potrzeba *= rng.uniform(0.85, 1.15)
        dostepne = [p for p in ps if not w_przestoju(p["id_pompy"], t)]
        stan = {}
        for p in ps:
            przyczyna, x = nasilenie(p["id_pompy"], t)
            stan[p["id_pompy"]] = (przyczyna, x)
        # pompy pracują naprzemiennie (pompa 1 w dni parzyste dłużej), awaryjna stoi
        udzial = {}
        if len(dostepne) == 2:
            a = 0.58 if doba.toordinal() % 2 == 0 else 0.42
            udzial = {ps[0]["id_pompy"]: a, ps[1]["id_pompy"]: 1 - a}
        elif len(dostepne) == 1:
            udzial = {dostepne[0]["id_pompy"]: 1.0}
        for p in ps:
            pid = p["id_pompy"]
            przyczyna, x = stan[pid]
            if pid not in udzial:
                wiersz = [0, 0, "", "", "", ""]
            else:
                q_spadek = 1 - (0.32 * x if przyczyna == "zapchanie" else 0.16 * x if przyczyna == "epizod" else 0)
                praca = min(60.0, potrzeba * udzial[pid] / q_spadek * (1 + (0.35 * x if przyczyna == "uszczelnienie" else 0)))
                praca = round(praca, 1)
                cykl = 9 if sciekowa else 25  # minuty jednego cyklu pracy
                zal = max(1, round(praca / cykl * rng.uniform(0.8, 1.2)))
                if przyczyna == "uszczelnienie":
                    zal = round(zal * (1 + 1.6 * x))
                if przyczyna == "zapchanie":
                    zal = round(zal * (1 + 0.5 * x))
                prad = p["prad_nominalny_a"] * rng.gauss(0.92, 0.015)
                prad *= 1 + {"zapchanie": 0.24, "epizod": 0.12, "silnik": 0.17, "uszczelnienie": 0.06}.get(przyczyna, 0) * x
                q = p["przeplyw_nominalny_m3h"] * rng.gauss(1.0, 0.03) * q_spadek
                drg = p["_drg0"] * rng.gauss(1.0, 0.06)
                drg *= 1 + {"łożysko": 2.4, "zapchanie": 0.35, "epizod": 0.18, "silnik": 0.15}.get(przyczyna, 0) * x
                temp = p["_temp0"] + 0.35 * temp_otoczenia + rng.gauss(0, 0.8)
                temp += {"łożysko": 17, "silnik": 22, "zapchanie": 4}.get(przyczyna, 0) * x
                if praca == 0:
                    wiersz = [0, 0, "", "", round(drg * 0.1, 2), round(temp - 6, 1)]
                else:
                    wiersz = [praca, zal, round(prad, 1), round(q, 1), round(drg, 2), round(temp, 1)]
                godziny_pracy[pid] += praca / 60
            # błędy danych
            if pid == ZAMROZONY[0] and ZAMROZONY[1] <= t < ZAMROZONY[2]:
                wiersz[4] = 2.71
            if rng.random() < 0.0004:
                wiersz[rng.choice([2, 3, 4, 5])] = -9999
            rekord = [t.strftime("%Y-%m-%d %H:%M"), oid, pid] + wiersz
            pliki[t.strftime("%Y-%m")].append(rekord)
            if t in ZMIANY_CZASU:
                pliki[t.strftime("%Y-%m")].append(rekord)
    t += timedelta(hours=1)

# ---------------------------------------------------------------------------
# 5. Zapis
# ---------------------------------------------------------------------------


def zapisz(sciezka, pola, wiersze):
    f = OUT / sciezka
    f.parent.mkdir(parents=True, exist_ok=True)
    with f.open("w", encoding="utf-8", newline="") as fh:
        wr = csv.writer(fh, delimiter=";")
        wr.writerow(pola)
        wr.writerows(wiersze)


zapisz("ewidencja/obiekty.csv", ["id_obiektu", "nazwa", "typ_obiektu", "strefa", "ulica", "odbiorcy",
                                 "rok_uruchomienia", "czy_zbiornik_retencyjny"],
       [[o[k] for k in ["id_obiektu", "nazwa", "typ_obiektu", "strefa", "ulica", "odbiorcy", "rok_uruchomienia",
                        "czy_zbiornik_retencyjny"]] for o in obiekty])
zapisz("gis/obiekty_polozenie.csv", ["id_obiektu", "szerokosc_geo", "dlugosc_geo"],
       [[o["id_obiektu"], o["lat"], o["lon"]] for o in obiekty])
POLA_P = ["id_pompy", "id_obiektu", "typ_pompy", "producent", "moc_kw", "przeplyw_nominalny_m3h",
          "prad_nominalny_a", "rok_montazu", "interwal_przegladu_dni", "licznik_godzin_pracy"]
zapisz("ewidencja/pompy.csv", POLA_P,
       [[p[k] for k in POLA_P[:-1]] + [round(p["_godziny0"] + godziny_pracy[p["id_pompy"]])] for p in pompy])
POLA_A = list(awarie[0].keys())
zapisz("utrzymanie/awarie_pomp.csv", POLA_A, [[a[k] for k in POLA_A] for a in awarie])
POLA_R = list(przeglady[0].keys())
zapisz("utrzymanie/przeglady.csv", POLA_R, [[x[k] for k in POLA_R] for x in przeglady])
for okres, wiersze in sorted(pliki.items()):
    zapisz(f"scada/pomiary_{okres}.csv", POLA, wiersze)

# ---------------------------------------------------------------------------
# 6. Klucz
# ---------------------------------------------------------------------------
n_pom = sum(len(v) for v in pliki.values())
a26 = [a for a in awarie if a["czas_awarii"].startswith("2026")]
print(f"Obiekty: {len(obiekty)}, pompy: {len(pompy)}, pomiary SCADA: {n_pom:,} wierszy w {len(pliki)} plikach")
print(f"Przeglądy: {len(przeglady)}; po terminie 30.11.2026: {len(PO_TERMINIE)}, termin w ciągu 30 dni: {len(WKROTCE)}")
print(f"Awarie pomp: {len(awarie)} (2025: {len(awarie) - len(a26)}, I–XI 2026: {len(a26)})")
for rok, lista in (("2025", [a for a in awarie if a["czas_awarii"].startswith("2025")]), ("2026", a26)):
    k = sum(a["koszt_naprawy_zl"] for a in lista)
    kp = sum(a["koszt_planowej_naprawy_szac_zl"] for a in lista)
    noc = sum(a["czy_wyjazd_nocny"] == "tak" for a in lista)
    przy = defaultdict(int)
    for a in lista:
        przy[a["przyczyna"]] += 1
    print(f"  {rok}: koszt awaryjny {k:,} zł, planowo szac. {kp:,} zł, wyjazdy nocne {noc}, przyczyny {dict(przy)}")
print("Bohater: PS-07/1, awaria 15.11.2026 02:40, zapchanie, 18 400 zł, wylanie ścieków; ślad od 25.10.2026")
print("Usterki w toku 30.11.2026 (model powinien je wskazać):", ", ".join(f"{p} ({c})" for p, c, _ in TRWAJACE_DEF))
