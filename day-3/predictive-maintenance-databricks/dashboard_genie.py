"""Buduje dashboard AI/BI „WiK – Stan pomp” (3 strony), przestrzeń Genie „WiK – Asystent utrzymania ruchu”
i harmonogram dashboardu z subskrypcją (PDF e-mailem co poniedziałek o 7:00).

Uruchomienie:  python dashboard_genie.py [--profil cloudkasper] [--bez-subskrypcji]
Najpierw:      python wdroz.py (tabele gold i wyniki modelu muszą istnieć)

Skrypt można uruchamiać wielokrotnie: dashboard i Genie o tej samej nazwie są aktualizowane.
"""
import argparse
import json
import sys
import uuid

from databricks.sdk import WorkspaceClient
from databricks.sdk.service import dashboards as dsh
from databricks.sdk.service.dashboards import Dashboard
from databricks.sdk.service.sql import StatementState

sys.stdout.reconfigure(encoding="utf-8")
ap = argparse.ArgumentParser()
ap.add_argument("--profil", default="cloudkasper")
ap.add_argument("--bez-subskrypcji", action="store_true")
args = ap.parse_args()

w = WorkspaceClient(profile=args.profil)
wh = next(iter(w.warehouses.list()))
ja = w.current_user.me()
FOLDER = f"/Users/{ja.user_name}/WiK – hurtownia pokazowa"  # obok dashboardów z Dnia 2
w.workspace.mkdirs(FOLDER)
G = "wik_demo.gold"
host = w.config.host.rstrip("/")

# ---------------------------------------------------------------------------
# Pomocnicze funkcje (jak w day-2/hurtownia-wik/dashboardy_genie.py)
# ---------------------------------------------------------------------------


def ds(name, label, sql):
    return {"name": name, "displayName": label, "queryLines": [l + "\n" for l in sql.strip().splitlines()]}


def f(name, expr):
    return {"name": name, "expression": expr}


def q(dataset, fields, disagg=False, name="main_query"):
    return [{"name": name, "query": {"datasetName": dataset, "fields": fields, "disaggregated": disagg}}]


def pos(x, y, wdt, h):
    return {"x": x, "y": y, "width": wdt, "height": h}


def frame(title, desc=None):
    fr = {"showTitle": True, "title": title}
    if desc:
        fr.update(showDescription=True, description=desc)
    return fr


def tekst(name, lines, p):
    return {"widget": {"name": name, "multilineTextboxSpec": {"lines": lines}}, "position": p}


def licznik(name, dataset, expr, title, p, fmt=None, desc=None):
    enc = {"fieldName": "wartosc", "displayName": title}
    if fmt:
        enc["format"] = fmt
    return {"widget": {"name": name, "queries": q(dataset, [f("wartosc", expr)]),
                       "spec": {"version": 2, "widgetType": "counter", "encodings": {"value": enc},
                                "frame": frame(title, desc)}}, "position": p}


def wykres(name, typ, dataset, x, y, title, p, kolor=None, x_typ="categorical", sort_y=False, stack=True, desc=None,
           kolory=None):
    """x, y, kolor: (nazwa_pola, wyrażenie, etykieta). y może być listą takich krotek (kilka serii)."""
    ys = y if isinstance(y, list) else [y]
    pola = [f(x[0], x[1])] + [f(a[0], a[1]) for a in ys] + ([f(kolor[0], kolor[1])] if kolor else [])
    xe = {"fieldName": x[0], "scale": {"type": x_typ}, "displayName": x[2]}
    if sort_y and x_typ == "categorical":
        xe["scale"]["sort"] = {"by": "y-reversed"}
    if len(ys) == 1:
        ye = {"fieldName": ys[0][0], "scale": {"type": "quantitative"}, "displayName": ys[0][2]}
    else:
        ye = {"scale": {"type": "quantitative"}, "fields": [{"fieldName": a[0], "displayName": a[2]} for a in ys]}
    enc = {"x": xe, "y": ye}
    if kolor:
        sc = {"type": "categorical"}
        if kolory:
            sc["mappings"] = [{"value": k, "color": {"themeColorType": "visualizationColors", "position": c}}
                              for k, c in kolory.items()]
        enc["color"] = {"fieldName": kolor[0], "scale": sc, "displayName": kolor[2]}
    spec = {"version": 3, "widgetType": typ, "encodings": enc, "frame": frame(title, desc)}
    if typ == "bar" and kolor and not stack:
        spec["mark"] = {"layout": "group"}
    return {"widget": {"name": name, "queries": q(dataset, pola), "spec": spec}, "position": p}


def punktowy(name, dataset, x, y, kolor, title, p, desc=None, kolory=None):
    pola = [f(x[0], f"`{x[0]}`"), f(y[0], f"`{y[0]}`"), f(kolor[0], f"`{kolor[0]}`")]
    sc = {"type": "categorical"}
    if kolory:
        sc["mappings"] = [{"value": k, "color": {"themeColorType": "visualizationColors", "position": c}}
                          for k, c in kolory.items()]
    enc = {"x": {"fieldName": x[0], "scale": {"type": "quantitative"}, "displayName": x[1]},
           "y": {"fieldName": y[0], "scale": {"type": "quantitative"}, "displayName": y[1]},
           "color": {"fieldName": kolor[0], "scale": sc, "displayName": kolor[1]}}
    return {"widget": {"name": name, "queries": q(dataset, pola, disagg=True),
                       "spec": {"version": 3, "widgetType": "scatter", "encodings": enc,
                                "frame": frame(title, desc)}}, "position": p}


def cieplna(name, dataset, x, y, kolor, title, p, desc=None):
    pola = [f(x[0], x[1]), f(y[0], y[1]), f(kolor[0], kolor[1])]
    enc = {"x": {"fieldName": x[0], "scale": {"type": "temporal"}, "displayName": x[2]},
           "y": {"fieldName": y[0], "scale": {"type": "categorical"}, "displayName": y[2]},
           "color": {"fieldName": kolor[0], "scale": {"type": "quantitative"}, "displayName": kolor[2]}}
    return {"widget": {"name": name, "queries": q(dataset, pola),
                       "spec": {"version": 3, "widgetType": "heatmap", "encodings": enc,
                                "frame": frame(title, desc)}}, "position": p}


def tabela(name, dataset, kolumny, title, p, desc=None):
    """kolumny: (pole, etykieta, typ) gdzie typ: string / integer / float / date."""
    cols = []
    for i, (pole, etykieta, typ) in enumerate(kolumny):
        c = {"fieldName": pole, "booleanValues": ["false", "true"], "imageUrlTemplate": "{{ @ }}",
             "imageTitleTemplate": "{{ @ }}", "imageWidth": "", "imageHeight": "", "linkUrlTemplate": "{{ @ }}",
             "linkTextTemplate": "{{ @ }}", "linkTitleTemplate": "{{ @ }}", "linkOpenInNewTab": True,
             "type": typ, "displayAs": "number" if typ in ("integer", "float") else ("datetime" if typ == "date" else "string"),
             "visible": True, "order": 100000 + i, "title": etykieta, "allowSearch": False,
             "alignContent": "right" if typ in ("integer", "float") else "left", "allowHTML": False,
             "highlightLinks": False, "useMonospaceFont": False, "preserveWhitespace": False, "displayName": etykieta}
        if typ == "integer":
            c["numberFormat"] = "#,##0"
        if typ == "float":
            c["numberFormat"] = "#,##0.0"
        if typ == "date":
            c["dateTimeFormat"] = "YYYY-MM-DD"
        cols.append(c)
    return {"widget": {"name": name, "queries": q(dataset, [f(k[0], f"`{k[0]}`") for k in kolumny], disagg=True),
                       "spec": {"version": 1, "widgetType": "table", "encodings": {"columns": cols},
                                "invisibleColumns": [], "allowHTMLByDefault": False, "itemsPerPage": 25,
                                "paginationSize": "default", "condensed": True, "withRowNumber": False,
                                "frame": frame(title, desc)}}, "position": p}


def mapa(name, dataset, lat, lon, kolor, extra, title, p, desc=None, kolory=None):
    pola = [f(lat, f"`{lat}`"), f(lon, f"`{lon}`"), f(kolor[0], f"`{kolor[0]}`")] + [f(e[0], f"`{e[0]}`") for e in extra]
    enc = {"coordinates": {"latitude": {"fieldName": lat, "displayName": "Szerokość"},
                           "longitude": {"fieldName": lon, "displayName": "Długość"}},
           "color": {"fieldName": kolor[0], "scale": {"type": "categorical", **({"mappings": [
               {"value": k, "color": {"themeColorType": "visualizationColors", "position": c}}
               for k, c in kolory.items()]} if kolory else {})}, "displayName": kolor[1]},
           "extra": [{"fieldName": e[0], "displayName": e[1]} for e in extra]}
    return {"widget": {"name": name, "queries": q(dataset, pola, disagg=True),
                       "spec": {"version": 2, "widgetType": "symbol-map", "encodings": enc,
                                "frame": frame(title, desc)}}, "position": p}


def filtr(name, pole, etykieta, datasety, p, jeden=False, domyslnie=None):
    queries = [{"name": f"{name}_{d}", "query": {"datasetName": d, "fields": [f(pole, f"`{pole}`")],
                                                  "disaggregated": False}} for d in datasety]
    fields = [{"fieldName": pole, "displayName": etykieta, "queryName": f"{name}_{d}"} for d in datasety]
    spec = {"version": 2, "widgetType": "filter-single-select" if jeden else "filter-multi-select",
            "encodings": {"fields": fields}, "frame": frame(etykieta)}
    if domyslnie:
        spec["selection"] = {"defaultSelection": {"values": {"dataType": "STRING", "values": [{"value": domyslnie}]}}}
    return {"widget": {"name": name, "queries": queries, "spec": spec}, "position": p}


ZL = {"type": "number-currency", "currencyCode": "PLN", "abbreviation": "compact",
      "decimalPlaces": {"type": "max", "places": 1}}
PROC = {"type": "number-plain", "decimalPlaces": {"type": "exact", "places": 1}}
STOPKA = "Dane fikcyjne do szkolenia AI · WiK Opole · stan na 30.11.2026"
# Paleta wizualizacji Databricks: 1 = niebieski, 2 = żółty, 3 = zielony, 4 = czerwony
KOLORY_STATUSU = {"Wysokie ryzyko": 4, "Przegląd po terminie": 2, "Przegląd w ciągu 30 dni": 1, "OK": 3}
KOLORY_PRZEGLADU = {"po terminie": 2, "w ciągu 30 dni": 1, "w terminie": 3}

# ---------------------------------------------------------------------------
# Dashboard „WiK – Stan pomp”
# ---------------------------------------------------------------------------
datasets = [
    ds("stan", "Stan pomp (dziś)", f"""
SELECT *, CASE WHEN status = 'Wysokie ryzyko' THEN 1 ELSE 0 END AS czy_wysokie_ryzyko,
       CASE WHEN status_przegladu = 'po terminie' THEN 1 ELSE 0 END AS czy_po_terminie,
       CASE WHEN dni_do_przegladu < 0 THEN concat(-dni_do_przegladu, ' dni po terminie')
            ELSE concat('za ', dni_do_przegladu, ' dni') END AS przeglad_opis
FROM {G}.ryzyko_pomp ORDER BY priorytet, ryzyko DESC"""),
    ds("obiekty", "Obiekty (mapa)", f"SELECT * FROM {G}.v_stan_obiektow"),
    ds("dzien", "Pomiary dzienne i ryzyko", f"""
SELECT d.id_pompy, d.strefa, d.dzien, d.praca_h, d.liczba_zalaczen, d.prad_sr_a, d.przeplyw_sr_m3h,
       d.drgania_sr_mm_s, d.temp_lozysk_sr_c, round(r.ryzyko * 100, 1) AS ryzyko_proc, 50 AS prog_alarmu_proc,
       CASE WHEN EXISTS (SELECT 1 FROM {G}.fakt_awarie_pomp a WHERE a.id_pompy = d.id_pompy
                         AND d.dzien >= date_sub(a.data_awarii, 21) AND d.dzien < a.data_awarii)
            THEN '3 tygodnie przed awarią' ELSE 'zwykła praca' END AS okres
FROM {G}.fakt_pompy_dzien d
LEFT JOIN {G}.ryzyko_pomp_dzien r ON r.id_pompy = d.id_pompy AND r.dzien = d.dzien
WHERE d.dzien >= '2026-06-01' AND d.praca_h > 0"""),
    ds("awarie", "Awarie pomp", f"""
SELECT nr_awarii, id_pompy, id_obiektu, strefa, data_awarii, miesiac, CAST(rok AS STRING) AS rok, przyczyna, opis,
       czas_przestoju_h, CASE WHEN czy_wyjazd_nocny THEN 'nocny wyjazd' ELSE 'w dzień' END AS pora,
       CASE WHEN czy_wylanie_sciekow THEN 'tak' ELSE 'nie' END AS wylanie_sciekow,
       koszt_naprawy_zl, koszt_planowej_naprawy_szac_zl, nadwyzka_kosztu_zl
FROM {G}.fakt_awarie_pomp"""),
    ds("koszty", "Koszty: awaryjnie vs planowo", f"""
SELECT miesiac, 'naprawy awaryjne' AS rodzaj, koszt_naprawy_zl AS kwota_zl FROM {G}.fakt_awarie_pomp WHERE rok = 2026
UNION ALL
SELECT miesiac, 'gdyby planowo (szac.)', koszt_planowej_naprawy_szac_zl FROM {G}.fakt_awarie_pomp WHERE rok = 2026"""),
    ds("ocena", "Ocena modelu: awarie VI–XI", f"""
SELECT nr_awarii, id_pompy, data_awarii, przyczyna, CAST(pierwszy_alarm AS DATE) AS pierwszy_alarm,
       CASE WHEN czy_wykryta THEN 1 ELSE 0 END AS wykryta, CAST(dni_wyprzedzenia AS INT) AS dni_wyprzedzenia
FROM {G}.ocena_modelu_awarie ORDER BY data_awarii"""),
    ds("alarmy", "Alarmy modelu", f"SELECT * FROM {G}.alarmy_modelu ORDER BY data_alarmu"),
    ds("przeglady", "Przeglądy", f"SELECT strefa, status_przegladu, id_pompy FROM {G}.dim_pompa"),
    ds("zalaczenia", "Załączenia tygodniowo", f"""
SELECT id_pompy, date_trunc('WEEK', dzien) AS tydzien, round(sum(liczba_zalaczen) / nullif(sum(praca_h), 0), 1) AS zalaczenia_na_h
FROM {G}.fakt_pompy_dzien WHERE dzien >= '2026-09-07' AND id_pompy LIKE 'PS-%' GROUP BY ALL"""),
]

strona_dzis = [
    tekst("tytul", ["## Stan pomp WiK — przepompownie ścieków i pompownie wody",
                    "Ryzyko awarii w ciągu 14 dni z modelu na danych SCADA + stan przeglądów. " + STOPKA], pos(0, 0, 6, 2)),
    licznik("k_pompy", "stan", "COUNT(`id_pompy`)", "Pompy", pos(0, 2, 1, 3)),
    licznik("k_ryzyko", "stan", "SUM(`czy_wysokie_ryzyko`)", "Wysokie ryzyko awarii", pos(1, 2, 2, 3)),
    licznik("k_po_terminie", "stan", "SUM(`czy_po_terminie`)", "Przeglądy po terminie", pos(3, 2, 2, 3)),
    licznik("k_awarie", "awarie", "COUNT(`nr_awarii`)", "Awarie pomp 2025–2026", pos(5, 2, 1, 3)),
    mapa("m_obiekty", "obiekty", "szerokosc_geo", "dlugosc_geo", ("status", "Stan"),
         [("nazwa", "Obiekt"), ("pompy_uwagi", "Pompy wymagające uwagi"), ("max_ryzyko_proc", "Najwyższe ryzyko [%]"),
          ("odbiorcy", "Odbiorcy")],
         "Mapa obiektów pompowych w Opolu", pos(0, 5, 4, 10),
         "Kolor = stan najgorszej pompy w obiekcie. Ulice fikcyjne, położenie przybliżone.", kolory=KOLORY_STATUSU),
    wykres("w_przeglady", "bar", "przeglady", ("strefa", "`strefa`", "Strefa"),
           ("pompy", "COUNT(`id_pompy`)", "Liczba pomp"), "Przeglądy okresowe wg stref", pos(4, 5, 2, 10),
           kolor=("status_przegladu", "`status_przegladu`", "Przegląd"), kolory=KOLORY_PRZEGLADU),
    tabela("t_do_przegladu", "stan", [("id_pompy", "Pompa", "string"), ("nazwa_obiektu", "Obiekt", "string"),
                                      ("status", "Stan", "string"), ("ryzyko_proc", "Ryzyko [%]", "integer"),
                                      ("glowny_sygnal", "Główny sygnał", "string"),
                                      ("przeglad_opis", "Przegląd", "string"), ("odbiorcy", "Odbiorcy", "integer"),
                                      ("strefa", "Strefa", "string")],
           "Do przeglądu w tym tygodniu", pos(0, 15, 6, 8),
           "Kolejność: wysokie ryzyko z modelu, potem przegląd po terminie, potem przegląd w ciągu 30 dni."),
]

strona_historia = [
    tekst("tytul2", ["## Historia pompy — co mówiły dane przed awarią",
                     "Wybierz pompę. Domyślnie PS-07/1: awaria 15.11.2026 o 2:40 (zapchanie). " + STOPKA], pos(0, 0, 4, 2)),
    filtr("f_pompa", "id_pompy", "Pompa", ["dzien", "awarie", "alarmy"], pos(4, 0, 2, 2), jeden=True, domyslnie="PS-07/1"),
    wykres("w_prad", "line", "dzien", ("dzien", "`dzien`", "Dzień"), ("prad", "AVG(`prad_sr_a`)", "Prąd silnika [A]"),
           "Prąd silnika [A]", pos(0, 2, 3, 6), x_typ="temporal"),
    wykres("w_przeplyw", "line", "dzien", ("dzien", "`dzien`", "Dzień"),
           ("q", "AVG(`przeplyw_sr_m3h`)", "Przepływ [m³/h]"), "Przepływ [m³/h]", pos(3, 2, 3, 6), x_typ="temporal"),
    wykres("w_drgania", "line", "dzien", ("dzien", "`dzien`", "Dzień"),
           ("drg", "AVG(`drgania_sr_mm_s`)", "Drgania [mm/s]"), "Drgania [mm/s]", pos(0, 8, 3, 6), x_typ="temporal"),
    wykres("w_temp", "line", "dzien", ("dzien", "`dzien`", "Dzień"),
           ("temp", "AVG(`temp_lozysk_sr_c`)", "Temperatura łożysk [°C]"), "Temperatura łożysk [°C]", pos(3, 8, 3, 6),
           x_typ="temporal"),
    wykres("w_ryzyko", "line", "dzien", ("dzien", "`dzien`", "Dzień"),
           [("ryzyko", "AVG(`ryzyko_proc`)", "Ryzyko z modelu [%]"), ("prog", "AVG(`prog_alarmu_proc`)", "Próg alarmu [%]")],
           "Ryzyko awarii w ciągu 14 dni [%] i próg alarmu", pos(0, 14, 4, 6), x_typ="temporal"),
    punktowy("s_prad_q", "dzien", ("przeplyw_sr_m3h", "Przepływ [m³/h]"), ("prad_sr_a", "Prąd [A]"),
             ("okres", "Okres"), "Prąd × przepływ: zapchanie odjeżdża od chmury", pos(4, 14, 2, 6),
             "Każdy punkt to jeden dzień. Zwykła praca = zwarta chmura.",
             kolory={"zwykła praca": 1, "3 tygodnie przed awarią": 4}),
    tabela("t_awarie_pompy", "awarie", [("nr_awarii", "Nr", "string"), ("data_awarii", "Data", "date"),
                                        ("przyczyna", "Przyczyna", "string"), ("opis", "Opis", "string"),
                                        ("czas_przestoju_h", "Przestój [h]", "integer"),
                                        ("koszt_naprawy_zl", "Koszt [zł]", "integer")],
           "Awarie tej pompy", pos(0, 20, 4, 5)),
    tabela("t_alarmy_pompy", "alarmy", [("nr_alarmu", "Alarm", "string"), ("data_alarmu", "Od", "date"),
                                        ("ocena", "Ocena", "string"), ("dni_przed_awaria", "Dni przed awarią", "integer")],
           "Alarmy modelu dla tej pompy", pos(4, 20, 2, 5)),
]

strona_wartosc = [
    tekst("tytul3", ["## Co to daje — test modelu i koszty",
                     "Model uczony na danych do maja 2026, sprawdzony na czerwcu–listopadzie 2026 (danych, których nie widział). "
                     + STOPKA], pos(0, 0, 6, 2)),
    licznik("k_wykryte", "ocena", "SUM(`wykryta`)", "Awarie VI–XI wskazane wcześniej", pos(0, 2, 2, 3)),
    licznik("k_wszystkie", "ocena", "COUNT(`nr_awarii`)", "Awarie VI–XI łącznie", pos(2, 2, 1, 3)),
    licznik("k_wyprz", "ocena", "AVG(`dni_wyprzedzenia`)", "Średnio dni przed awarią", pos(3, 2, 1, 3), PROC),
    licznik("k_koszt", "awarie", "SUM(`nadwyzka_kosztu_zl`)", "Nadwyżka: awaria zamiast planowej naprawy", pos(4, 2, 2, 3), ZL,
            "2025–2026, szacunek: koszt awaryjny minus koszt planowej naprawy"),
    wykres("w_alarmy", "bar", "alarmy", ("ocena", "`ocena`", "Ocena alarmu"), ("n", "COUNT(`nr_alarmu`)", "Liczba alarmów"),
           "Alarmy modelu: trafne, fałszywe, w toku", pos(0, 5, 2, 6),
           desc="Trafny = awaria w ciągu 21 dni. Fałszywy = brygada pojechała, a awarii nie było."),
    wykres("w_przyczyny", "bar", "awarie", ("przyczyna", "`przyczyna`", "Przyczyna"),
           ("n", "COUNT(`nr_awarii`)", "Liczba awarii"), "Przyczyny awarii pomp — zapchania na czele", pos(2, 5, 2, 6),
           kolor=("rok", "`rok`", "Rok"), sort_y=True, stack=False,
           desc="Zapchanie = szmaty i chusteczki nawilżane w ściekach."),
    wykres("w_koszty", "bar", "koszty", ("miesiac", "`miesiac`", "Miesiąc"), ("kwota", "SUM(`kwota_zl`)", "Koszt [zł]"),
           "Koszt napraw 2026: awaryjnie vs planowo", pos(4, 5, 2, 6), kolor=("rodzaj", "`rodzaj`", "Rodzaj"),
           x_typ="temporal", stack=False, kolory={"naprawy awaryjne": 4, "gdyby planowo (szac.)": 3}),
    wykres("w_noc", "bar", "awarie", ("miesiac", "`miesiac`", "Miesiąc"), ("n", "COUNT(`nr_awarii`)", "Liczba awarii"),
           "Awarie pomp w miesiącach — ile w nocy", pos(0, 11, 3, 6), kolor=("pora", "`pora`", "Pora"), x_typ="temporal",
           kolory={"nocny wyjazd": 4, "w dzień": 1}),
    cieplna("h_zalaczenia", "zalaczenia", ("tydzien", "`tydzien`", "Tydzień"), ("id_pompy", "`id_pompy`", "Pompa"),
            ("z", "AVG(`zalaczenia_na_h`)", "Załączenia na godzinę pracy"),
            "Załączenia na godzinę pracy (przepompownie, IX–XI 2026)", pos(3, 11, 3, 6),
            "Jasne pasy = pompa załącza się częściej niż zwykle (np. uszczelnienie, zapchanie)."),
    tabela("t_ocena", "ocena", [("nr_awarii", "Awaria", "string"), ("id_pompy", "Pompa", "string"),
                                ("data_awarii", "Data awarii", "date"), ("przyczyna", "Przyczyna", "string"),
                                ("pierwszy_alarm", "Pierwszy alarm", "date"),
                                ("dni_wyprzedzenia", "Dni wcześniej", "integer")],
           "Awarie VI–XI 2026: czy model ostrzegł?", pos(0, 17, 6, 7)),
]

spec = {"datasets": datasets, "pages": [
    {"name": "dzis", "displayName": "Dziś", "pageType": "PAGE_TYPE_CANVAS", "layout": strona_dzis},
    {"name": "historia", "displayName": "Historia pompy", "pageType": "PAGE_TYPE_CANVAS", "layout": strona_historia},
    {"name": "wartosc", "displayName": "Wartość", "pageType": "PAGE_TYPE_CANVAS", "layout": strona_wartosc},
]}

NAZWA = "WiK – Stan pomp"
istniejace = {d.display_name: d for d in w.lakeview.list()}
body = Dashboard(display_name=NAZWA, serialized_dashboard=json.dumps(spec, ensure_ascii=False),
                 warehouse_id=wh.id, parent_path=FOLDER)
d = w.lakeview.update(istniejace[NAZWA].dashboard_id, body) if NAZWA in istniejace else w.lakeview.create(body)
w.lakeview.publish(d.dashboard_id, embed_credentials=True, warehouse_id=wh.id)
print(f"Dashboard: {NAZWA}\n  {host}/dashboardsv3/{d.dashboard_id}/published")

# Harmonogram + subskrypcja: PDF dashboardu e-mailem co poniedziałek o 7:00
if not args.bez_subskrypcji:
    NAZWA_HARM = "Poniedziałek 7:00 — PDF dla kierownika utrzymania ruchu"
    harm = next((s for s in w.lakeview.list_schedules(d.dashboard_id) if s.display_name == NAZWA_HARM), None)
    if harm is None:
        harm = w.lakeview.create_schedule(d.dashboard_id, dsh.Schedule(
            display_name=NAZWA_HARM, warehouse_id=wh.id,
            cron_schedule=dsh.CronSchedule(quartz_cron_expression="0 0 7 ? * MON", timezone_id="Europe/Warsaw")))
        w.lakeview.create_subscription(d.dashboard_id, harm.schedule_id, dsh.Subscription(
            subscriber=dsh.Subscriber(user_subscriber=dsh.SubscriptionSubscriberUser(user_id=int(ja.id)))))
    print(f"Subskrypcja: {NAZWA_HARM} → {ja.user_name}")

# ---------------------------------------------------------------------------
# Opisy kolumn (pomagają Genie) i przestrzeń Genie
# ---------------------------------------------------------------------------


def sql(stmt):
    r = w.statement_execution.execute_statement(warehouse_id=wh.id, statement=stmt, wait_timeout="50s")
    if r.status.state != StatementState.SUCCEEDED:
        raise RuntimeError(f"{r.status.state}: {r.status.error.message if r.status.error else ''}\n{stmt[:200]}")


OPISY = {
    "ryzyko_pomp": {
        "ryzyko": "Prawdopodobieństwo awarii pompy w ciągu 14 dni wg modelu (0–1), stan na 30.11.2026",
        "ryzyko_proc": "Ryzyko awarii w ciągu 14 dni w procentach",
        "status": "Wysokie ryzyko (ryzyko ≥ 50 %) / Przegląd po terminie / Przegląd w ciągu 30 dni / OK",
        "priorytet": "1 = wysokie ryzyko, 2 = przegląd po terminie, 3 = przegląd w ciągu 30 dni, 4 = OK",
        "glowny_sygnal": "Najbardziej odstający sygnał z ostatnich 7 dni względem normy pompy",
        "dni_do_przegladu": "Dni do terminu przeglądu; ujemne = po terminie",
        "odbiorcy": "Liczba odbiorców obsługiwanych przez obiekt (mieszkańcy / punkty)",
    },
    "fakt_pompy_dzien": {
        "praca_h": "Godziny pracy pompy w dobie", "liczba_zalaczen": "Liczba uruchomień pompy w dobie",
        "prad_sr_a": "Średni prąd silnika [A] w godzinach pracy", "przeplyw_sr_m3h": "Średni przepływ [m³/h] w godzinach pracy",
        "drgania_sr_mm_s": "Średnie drgania [mm/s]; NULL gdy czujnik zamrożony",
        "temp_lozysk_sr_c": "Średnia temperatura łożysk [°C]", "czy_brak_danych": "Mniej niż 24 godziny pomiarów (brak łączności)",
    },
    "fakt_awarie_pomp": {
        "przyczyna": "zapchanie / łożysko / uszczelnienie / silnik", "koszt_naprawy_zl": "Koszt naprawy awaryjnej [zł]",
        "koszt_planowej_naprawy_szac_zl": "Szacowany koszt, gdyby usterkę usunięto planowo przed awarią [zł]",
        "nadwyzka_kosztu_zl": "Koszt awaryjny minus szacowany koszt planowy [zł]",
        "czy_wyjazd_nocny": "Awaria między 22:00 a 6:00 — nocny wyjazd brygady",
    },
}
for tabela_, kol in OPISY.items():
    for k, opis in kol.items():
        sql(f"ALTER TABLE {G}.{tabela_} ALTER COLUMN {k} COMMENT '{opis}'")


def gid():
    return uuid.uuid4().hex


TABELE = ["dim_pompa", "dim_obiekt_pompowy", "fakt_pompy_dzien", "fakt_awarie_pomp", "fakt_przeglady_pomp",
          "ryzyko_pomp", "ryzyko_pomp_dzien", "alarmy_modelu", "ocena_modelu_awarie", "v_stan_obiektow"]
INSTRUKCJE = """Jesteś asystentem kierownika utrzymania ruchu w Wodociągach i Kanalizacji w Opolu (WiK). Odpowiadasz zawsze po polsku, krótko i konkretnie.
Dane są fikcyjne (do szkolenia): 26 obiektów pompowych (PS = przepompownia ścieków, PW = pompownia wody), po 2 pompy (np. PS-07/1). Pomiary SCADA od stycznia 2025 do 30.11.2026. Stan na dziś = 30.11.2026.
Ryzyko awarii z modelu jest w ryzyko_pomp (stan na dziś) i ryzyko_pomp_dzien (dzień po dniu od 1.06.2026). Wysokie ryzyko = ryzyko ≥ 0,5. Podawaj ryzyko w procentach.
Stan przeglądów: dim_pompa.status_przegladu i dni_do_przegladu (ujemne = po terminie). Historia przeglądów w fakt_przeglady_pomp.
Pomiary dzienne pomp: fakt_pompy_dzien (prąd, przepływ, drgania, temperatura łożysk, załączenia). Gdy ktoś prosi o wykres sygnału pompy, użyj tej tabeli i dnia jako osi X.
Awarie pomp i ich koszty: fakt_awarie_pomp. Zapchanie = szmaty i chusteczki nawilżane w wirniku.
Alarmy modelu i ich ocena: alarmy_modelu (trafny / fałszywy / w toku) i ocena_modelu_awarie (czy model ostrzegł przed awarią i ile dni wcześniej).
Kwoty w złotych, zaokrąglaj do pełnych złotych lub tys. zł. Nazwy miesięcy po polsku.
Model tylko podpowiada przegląd; nie steruje pompami. Jeśli ktoś pyta o sterowanie pompami lub zmianę nastaw SCADA — odpowiedz, że ten asystent tego nie robi."""
PYTANIA = [
    "Które pompy mają dziś wysokie ryzyko awarii i dlaczego?",
    "Które pompy mają przegląd po terminie?",
    "Pokaż prąd i przepływ pompy PS-07/1 w październiku i listopadzie 2026",
    "Które obiekty z wysokim ryzykiem obsługują najwięcej odbiorców?",
    "Ile kosztowały awarie pomp w 2026 i jaka była najczęstsza przyczyna?",
    "Ile przeglądów trzeba wykonać w grudniu w strefie Północ?",
]
PRZYKLADY_SQL = [
    ("Które pompy mają wysokie ryzyko awarii?",
     f"SELECT id_pompy, nazwa_obiektu, strefa, ryzyko_proc, glowny_sygnal, status_przegladu, odbiorcy\n"
     f"FROM {G}.ryzyko_pomp WHERE status = 'Wysokie ryzyko' ORDER BY ryzyko DESC"),
    ("Które pompy mają przegląd po terminie?",
     f"SELECT id_pompy, nazwa_obiektu, strefa, termin_przegladu, -dni_do_przegladu AS dni_po_terminie\n"
     f"FROM {G}.dim_pompa WHERE status_przegladu = 'po terminie' ORDER BY dni_do_przegladu"),
    ("Ile kosztowały awarie pomp wg przyczyny w 2026?",
     f"SELECT przyczyna, count(*) AS liczba_awarii, sum(koszt_naprawy_zl) AS koszt_zl,\n"
     f"       sum(koszt_planowej_naprawy_szac_zl) AS koszt_gdyby_planowo_zl\n"
     f"FROM {G}.fakt_awarie_pomp WHERE rok = 2026 GROUP BY przyczyna ORDER BY liczba_awarii DESC"),
    ("Ile awarii model wskazał wcześniej?",
     f"SELECT count(*) AS awarie, sum(CASE WHEN czy_wykryta THEN 1 ELSE 0 END) AS wykryte,\n"
     f"       round(avg(dni_wyprzedzenia), 1) AS srednio_dni_wczesniej FROM {G}.ocena_modelu_awarie"),
]
space = {
    "version": 1,
    "config": {"sample_questions": sorted([{"id": gid(), "question": [p]} for p in PYTANIA], key=lambda x: x["id"])},
    "data_sources": {"tables": [{"identifier": f"{G}.{t}"} for t in sorted(TABELE)]},
    "instructions": {
        "text_instructions": [{"id": gid(), "content": [l + "\n" for l in INSTRUKCJE.splitlines()]}],
        "example_question_sqls": sorted([{"id": gid(), "question": [p], "sql": [l + "\n" for l in s.splitlines()]}
                                         for p, s in PRZYKLADY_SQL], key=lambda x: x["id"]),
    },
}
TYTUL = "WiK – Asystent utrzymania ruchu (Genie)"
OPIS = ("Pytaj po polsku o stan pomp, ryzyko awarii, przeglądy, awarie i koszty w przepompowniach i pompowniach WiK. "
        "Dane fikcyjne do szkolenia AI, stan na 30.11.2026.")
stary = next((s for s in (w.genie.list_spaces().spaces or []) if s.title == TYTUL), None)
if stary:
    s = w.genie.update_space(stary.space_id, serialized_space=json.dumps(space, ensure_ascii=False),
                             title=TYTUL, description=OPIS, warehouse_id=wh.id)
else:
    s = w.genie.create_space(wh.id, json.dumps(space, ensure_ascii=False), title=TYTUL, description=OPIS,
                             parent_path=FOLDER)
print(f"Genie: {TYTUL}\n  {host}/genie/rooms/{s.space_id}")
