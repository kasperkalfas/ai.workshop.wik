# Databricks notebook source
# MAGIC %md
# MAGIC # Raport dla zarządu: stan pomp WiK (job 1. dnia miesiąca)
# MAGIC
# MAGIC Notatnik sam składa prezentację (PPTX) i PDF z danych warstwy gold i zapisuje je do woluminu
# MAGIC `/Volumes/wik_demo/gold/raporty/`.
# MAGIC
# MAGIC **Podział pracy:** liczby i wykresy liczy SQL. Model językowy (gpt-oss-120b w Databricks) pisze
# MAGIC tylko 3–4 zdania komentarza i dostaje wyłącznie gotowe liczby. Potem automat sprawdza, czy każda
# MAGIC liczba w komentarzu jest w danych. Jeśli nie — raport idzie bez komentarza AI, z oznaczeniem.

# COMMAND ----------

# MAGIC %pip install -q python-pptx "databricks-sdk[openai]>=0.60" httpx
# MAGIC %restart_python

# COMMAND ----------

import json
import re
import shutil
from pathlib import Path

import matplotlib
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.backends.backend_pdf import PdfPages  # noqa: E402

G = "wik_demo.gold"
OKRES, OKRES_NAZWA = "2026-11", "listopad 2026"
LLM = "databricks-gpt-oss-120b"
BOHATER = "PS-07/1"
TMP = Path("/tmp/raport_pomp")
TMP.mkdir(exist_ok=True)
CEL = Path("/Volumes/wik_demo/gold/raporty")

KORAL, CIEMNY, JASNY, BRAZ = "#F66A53", "#181818", "#FCD5CF", "#5A4E4A"
KOLOR_STATUSU = {"Wysokie ryzyko": "#FF3621", "Przegląd po terminie": "#FFAB00",
                 "Przegląd w ciągu 30 dni": "#077A9D", "OK": "#00A972"}
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.edgecolor": "#999999", "axes.titleweight": "bold"})


def q(s):
    return spark.sql(s).toPandas()


# COMMAND ----------

# MAGIC %md ## 1. Liczby (tylko SQL)

# COMMAND ----------

pompy = q(f"SELECT * FROM {G}.ryzyko_pomp")
obiekty = q(f"SELECT * FROM {G}.v_stan_obiektow")
awarie = q(f"SELECT * FROM {G}.fakt_awarie_pomp WHERE rok = 2026")
ocena = q(f"SELECT * FROM {G}.ocena_modelu_awarie")
przeglady_strefy = q(f"""SELECT strefa, status_przegladu, count(*) AS pompy FROM {G}.dim_pompa
                         GROUP BY ALL ORDER BY strefa""")
historia = q(f"""SELECT d.dzien, d.prad_sr_a, d.przeplyw_sr_m3h, r.ryzyko FROM {G}.fakt_pompy_dzien d
                 LEFT JOIN {G}.ryzyko_pomp_dzien r ON r.id_pompy = d.id_pompy AND r.dzien = d.dzien
                 WHERE d.id_pompy = '{BOHATER}' AND d.dzien BETWEEN '2026-10-01' AND '2026-11-30' ORDER BY d.dzien""")
aw_b = awarie[awarie.id_pompy == BOHATER].iloc[-1]
alarm_b = ocena[ocena.nr_awarii == aw_b.nr_awarii].iloc[0]
top = pompy.sort_values(["priorytet", "ryzyko"], ascending=[True, False]).head(5).copy()
top["obiekt"] = top.nazwa_obiektu.str.replace("Przepompownia ścieków ", "").str.replace("Pompownia wody ", "")
aw_mies = awarie[awarie.miesiac.astype(str).str.startswith(OKRES)]

fakty = {
    "okres": OKRES_NAZWA,
    "liczba_pomp": int(len(pompy)),
    "liczba_obiektow": int(len(obiekty)),
    "pompy_wysokie_ryzyko": int((pompy.status == "Wysokie ryzyko").sum()),
    "pompy_wysokie_ryzyko_lista": ", ".join(pompy[pompy.status == "Wysokie ryzyko"].sort_values("ryzyko", ascending=False).id_pompy),
    "przeglady_po_terminie": int((pompy.status_przegladu == "po terminie").sum()),
    "przeglady_do_wykonania_w_ciagu_30_dni": int((pompy.status_przegladu == "w ciągu 30 dni").sum()),
    "awarie_w_miesiacu": int(len(aw_mies)),
    "awarie_od_poczatku_roku": int(len(awarie)),
    "koszt_awarii_od_poczatku_roku_tys_zl": int(round(awarie.koszt_naprawy_zl.astype(float).sum() / 1000)),
    "szacowany_koszt_gdyby_naprawy_planowe_tys_zl": int(round(awarie.koszt_planowej_naprawy_szac_zl.astype(float).sum() / 1000)),
    "najczestsza_przyczyna": awarie.przyczyna.value_counts().index[0],
    "liczba_zapchan": int((awarie.przyczyna == "zapchanie").sum()),
    "test_modelu_VI_XI_awarie_wskazane_wczesniej": f"{int(ocena.czy_wykryta.sum())} z {len(ocena)}",
    "test_modelu_srednio_dni_przed_awaria": int(round(ocena.dni_wyprzedzenia.mean())),
    "awaria_miesiaca": f"{BOHATER}, {pd.Timestamp(aw_b.czas_awarii):%d.%m.%Y}, przyczyna: {aw_b.przyczyna}, "
                       f"koszt {int(aw_b.koszt_naprawy_zl):,} zł".replace(",", " "),
    "awaria_miesiaca_model_ostrzegl_dni_wczesniej": int(alarm_b.dni_wyprzedzenia) if alarm_b.czy_wykryta else None,
}
print(json.dumps(fakty, ensure_ascii=False, indent=1))

# COMMAND ----------

# MAGIC %md ## 2. Komentarz AI i sprawdzenie liczb

# COMMAND ----------

from databricks.sdk import WorkspaceClient  # noqa: E402

klient = WorkspaceClient().serving_endpoints.get_open_ai_client()
liczba = re.compile(r"\d+(?:[.,]\d+)?")
dozwolone = {x.replace(",", ".") for x in liczba.findall(json.dumps(fakty, ensure_ascii=False))} | {"14"}
dozwolone |= {czesc for x in list(dozwolone) for czesc in x.split(".")}  # „15.11.2026” → też 15, 11
PROMPT = ("Jesteś analitykiem utrzymania ruchu w Wodociągach i Kanalizacji w Opolu. Napisz komentarz do miesięcznego "
          "raportu o stanie pomp dla zarządu: 3–4 krótkie zdania po polsku, prostym językiem, bez nagłówków, "
          "list i formatowania. Zacznij od najważniejszej decyzji na ten miesiąc. Używaj WYŁĄCZNIE liczb z danych "
          "poniżej, bez przeliczania i bez dodawania własnych liczb ani procentów. Zasady: model ryzyka tylko "
          "podpowiada przegląd — rekomenduj PRZEGLĄD pomp z wysokim ryzykiem w tym tygodniu, nie wymianę ani "
          "wyłączenie. Przeglądy „do wykonania w ciągu 30 dni” jeszcze się nie odbyły. Koszt „gdyby naprawy planowe” "
          "to szacunek, ile kosztowałyby te same usterki usunięte przed awarią. Dane:\n")


def tekst(content):
    if isinstance(content, list):
        return "".join(p.get("text", "") for p in content if isinstance(p, dict) and p.get("type") == "text")
    return content or ""


komentarz, zrodlo = None, "brak"
for proba in range(3):
    r = klient.chat.completions.create(model=LLM, max_tokens=1500, temperature=0.2,
                                       messages=[{"role": "user", "content": PROMPT + json.dumps(fakty, ensure_ascii=False)}])
    kandydat = re.sub(r"\s+", " ", tekst(r.choices[0].message.content)).strip()
    obce = [x for x in liczba.findall(kandydat) if x.replace(",", ".") not in dozwolone]
    print(f"Próba {proba + 1}: {kandydat}\n  liczby spoza danych: {obce or 'brak'}")
    if kandydat and not obce:
        komentarz, zrodlo = kandydat, f"Komentarz: model {LLM.replace('databricks-', '')} w Databricks na podstawie liczb z hurtowni. Liczby sprawdzone automatycznie, treść zatwierdza człowiek przed wysłaniem."
        break
if komentarz is None:
    komentarz = (f"W {OKRES_NAZWA} {fakty['pompy_wysokie_ryzyko']} pompy mają wysokie ryzyko awarii, "
                 f"a {fakty['przeglady_po_terminie']} przeglądów jest po terminie.")
    zrodlo = "Komentarz AI odrzucony (liczby niezgodne z danymi) — zastąpiony szablonem."

# COMMAND ----------

# MAGIC %md ## 3. Wykresy

# COMMAND ----------


def zapisz(fig, nazwa):
    p = TMP / f"{nazwa}.png"
    fig.savefig(p, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return p


# Mapa obiektów (bez podkładu — działa bez internetu)
fig, ax = plt.subplots(figsize=(7.2, 5.4))
for status, kol in KOLOR_STATUSU.items():
    o = obiekty[obiekty.status == status]
    ax.scatter(o.dlugosc_geo, o.szerokosc_geo, s=o.odbiorcy.astype(float) / 25 + 40, c=kol, label=f"{status} ({len(o)})",
               edgecolor="white", linewidth=1.2, zorder=3)
for i, (_, o) in enumerate(obiekty[obiekty.status != "OK"].sort_values(["dlugosc_geo"]).iterrows()):
    ax.annotate(o.id_obiektu, (o.dlugosc_geo, o.szerokosc_geo), xytext=(7, 5) if i % 2 else (7, -11),
                textcoords="offset points", fontsize=8, color=CIEMNY, fontweight="bold")
for strefa, (lo, la) in {"PÓŁNOC": (17.925, 50.705), "POŁUDNIE": (17.918, 50.633), "WSCHÓD": (17.978, 50.652),
                         "ZACHÓD": (17.866, 50.688), "CENTRUM": (17.935, 50.672)}.items():
    ax.text(lo, la, strefa, fontsize=9, color="#BBBBBB", ha="center", fontweight="bold")
ax.set_xticks([]), ax.set_yticks([])
for s in ax.spines.values():
    s.set_visible(False)
ax.set_facecolor("#FAF6F5")
from matplotlib.lines import Line2D  # noqa: E402
ax.legend(handles=[Line2D([], [], marker="o", ls="", markersize=8, color=k, label=f"{s} ({(obiekty.status == s).sum()})")
                   for s, k in KOLOR_STATUSU.items()], loc="lower left", fontsize=8, frameon=False)
png_mapa = zapisz(fig, "mapa")

# Przeglądy wg stref
tab = przeglady_strefy.pivot_table(index="strefa", columns="status_przegladu", values="pompy", fill_value=0)
tab = tab.reindex(columns=[c for c in ["po terminie", "w ciągu 30 dni", "w terminie"] if c in tab.columns])
fig, ax = plt.subplots(figsize=(7.2, 4.2))
lewo = pd.Series(0, index=tab.index)
for kol, barwa in zip(tab.columns, ["#FFAB00", "#077A9D", "#00A972"]):
    ax.barh(tab.index, tab[kol], left=lewo, color=barwa, label=kol)
    for i, (v, l) in enumerate(zip(tab[kol], lewo)):
        if v:
            ax.text(l + v / 2, i, str(int(v)), ha="center", va="center", color="white", fontweight="bold")
    lewo += tab[kol]
ax.set_xlabel("Liczba pomp"), ax.legend(frameon=False, loc="lower right", fontsize=9)
png_przeglady = zapisz(fig, "przeglady")

# Historia PS-07/1
h = historia.copy()
h["dzien"] = pd.to_datetime(h.dzien)
fig, ax = plt.subplots(figsize=(9.5, 4.2))
ax.plot(h.dzien, h.prad_sr_a, color=KORAL, lw=2.2, label="Prąd silnika [A]")
ax.set_ylabel("Prąd [A]", color=KORAL)
ax2 = ax.twinx()
ax2.plot(h.dzien, h.przeplyw_sr_m3h, color="#077A9D", lw=2.2, label="Przepływ [m³/h]")
ax2.set_ylabel("Przepływ [m³/h]", color="#077A9D")
ax2.spines["right"].set_visible(True)
d_aw = pd.Timestamp(aw_b.data_awarii)
ax.axvline(d_aw, color="#FF3621", lw=2, ls="--")
ax.text(d_aw, ax.get_ylim()[1], f" awaria {d_aw:%d.%m}", color="#FF3621", va="top", fontweight="bold")
if alarm_b.czy_wykryta:
    d_al = pd.Timestamp(alarm_b.pierwszy_alarm)
    ax.axvline(d_al, color=BRAZ, lw=1.5, ls=":")
    ax.text(d_al, ax.get_ylim()[1], f" alarm modelu {d_al:%d.%m}\n {int(alarm_b.dni_wyprzedzenia)} dni wcześniej",
            color=BRAZ, va="top", fontsize=9)
import matplotlib.dates as mdates  # noqa: E402
ax.xaxis.set_major_locator(mdates.WeekdayLocator(byweekday=0))
ax.xaxis.set_major_formatter(mdates.DateFormatter("%d.%m"))
ax.legend(loc="upper left", bbox_to_anchor=(0, 0.85), frameon=False, fontsize=9)
ax2.legend(loc="upper left", bbox_to_anchor=(0, 0.75), frameon=False, fontsize=9)
png_historia = zapisz(fig, "historia")

# Awarie i koszty 2026
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4), gridspec_kw={"width_ratios": [1.2, 1]})
prz = awarie.przyczyna.value_counts()
a1.barh(prz.index[::-1], prz.values[::-1], color=[KORAL if p == "zapchanie" else "#C9B8B4" for p in prz.index[::-1]])
for i, v in enumerate(prz.values[::-1]):
    a1.text(v + 0.1, i, str(v), va="center", fontweight="bold")
a1.set_title("Awarie pomp I–XI 2026 wg przyczyny", fontsize=11)
koszty = [fakty["koszt_awarii_od_poczatku_roku_tys_zl"], fakty["szacowany_koszt_gdyby_naprawy_planowe_tys_zl"]]
a2.bar(["naprawy\nawaryjne", "gdyby\nplanowe (szac.)"], koszty, color=["#FF3621", "#00A972"], width=0.55)
for i, v in enumerate(koszty):
    a2.text(i, v, f"{v} tys. zł", ha="center", va="bottom", fontweight="bold")
a2.set_title("Koszt napraw I–XI 2026", fontsize=11), a2.set_yticks([])
png_awarie = zapisz(fig, "awarie")

# COMMAND ----------

# MAGIC %md ## 4. Prezentacja (PPTX)

# COMMAND ----------

from pptx import Presentation  # noqa: E402
from pptx.dml.color import RGBColor  # noqa: E402
from pptx.enum.text import PP_ALIGN  # noqa: E402
from pptx.util import Inches, Pt  # noqa: E402

TYT, TRESC = "Geologica SemiBold", "Karla"
prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
STOPKA = f"WiK Opole · Utrzymanie ruchu · stan na 30.11.2026 · dane fikcyjne do szkolenia AI · raport wygenerowany automatycznie w Databricks"


def rgb(h):
    return RGBColor.from_string(h.lstrip("#"))


def pole(sl, x, y, w, h, tekst_, rozmiar=14, kolor=CIEMNY, font=TRESC, bold=False, wyr=PP_ALIGN.LEFT):
    tb = sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    for i, linia in enumerate(tekst_.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = wyr
        r = p.add_run()
        r.text = linia
        r.font.size, r.font.name, r.font.bold, r.font.color.rgb = Pt(rozmiar), font, bold, rgb(kolor)
    return tb


def slajd(tytul, podtytul=None):
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    pas = sl.shapes.add_shape(1, 0, 0, Inches(0.18), prs.slide_height)
    pas.fill.solid()
    pas.fill.fore_color.rgb = rgb(KORAL)
    pas.line.fill.background()
    pole(sl, 0.6, 0.35, 12, 0.8, tytul, 30, CIEMNY, TYT)
    if podtytul:
        pole(sl, 0.6, 1.1, 12, 0.5, podtytul, 15, BRAZ)
    pole(sl, 0.6, 7.0, 12.2, 0.3, STOPKA, 9, "#999999")
    return sl


def kafel(sl, x, y, wartosc, opis, kolor):
    k = sl.shapes.add_shape(1, Inches(x), Inches(y), Inches(2.85), Inches(1.45))
    k.fill.solid()
    k.fill.fore_color.rgb = rgb("#FAF6F5")
    k.line.color.rgb = rgb(JASNY)
    pole(sl, x + 0.15, y + 0.08, 2.6, 0.8, str(wartosc), 36, kolor, TYT, bold=True)
    pole(sl, x + 0.15, y + 0.9, 2.6, 0.5, opis, 12, BRAZ)


# 1. Podsumowanie
sl = slajd(f"Stan pomp WiK — {OKRES_NAZWA}", "Przepompownie ścieków i pompownie wody: 26 obiektów, 52 pompy")
for i, (w_, o_, k_) in enumerate([(fakty["pompy_wysokie_ryzyko"], "pompy z wysokim ryzykiem awarii", "#FF3621"),
                                  (fakty["przeglady_po_terminie"], "przeglądów po terminie", "#C98A00"),
                                  (fakty["awarie_w_miesiacu"], f"awarie pomp w miesiącu", CIEMNY),
                                  (f"{fakty['koszt_awarii_od_poczatku_roku_tys_zl']} tys.", "zł za awarie od początku roku", CIEMNY)]):
    kafel(sl, 0.6 + i * 3.08, 1.85, w_, o_, k_)
ramka = sl.shapes.add_shape(1, Inches(0.6), Inches(3.65), Inches(12.1), Inches(2.9))
ramka.fill.solid()
ramka.fill.fore_color.rgb = rgb("#FFF4F1")
ramka.line.fill.background()
pole(sl, 0.85, 3.8, 11.6, 0.4, "Komentarz", 13, KORAL, TYT, bold=True)
pole(sl, 0.85, 4.25, 11.6, 2.0, komentarz, 15, CIEMNY)
pole(sl, 0.85, 6.15, 11.6, 0.35, zrodlo, 10, "#999999")

# 2. Mapa
sl = slajd("Gdzie są problemy", "Kolor = stan najgorszej pompy w obiekcie, wielkość = liczba odbiorców")
sl.shapes.add_picture(str(png_mapa), Inches(0.6), Inches(1.6), height=Inches(5.3))
uwagi = obiekty[obiekty.status != "OK"].sort_values("max_ryzyko_proc", ascending=False)
pole(sl, 8.0, 1.7, 4.9, 5.2, "\n".join(f"{r.id_obiektu} ({r.strefa}): {r.pompy_uwagi}" for _, r in uwagi.head(12).iterrows()),
     11, CIEMNY)

# 3. Przeglądy
sl = slajd("Przeglądy okresowe wg stref", f"{fakty['przeglady_po_terminie']} po terminie, "
           f"{fakty['przeglady_do_wykonania_w_ciagu_30_dni']} do wykonania w ciągu 30 dni")
sl.shapes.add_picture(str(png_przeglady), Inches(0.6), Inches(1.7), height=Inches(4.9))
po_t = pompy[pompy.status_przegladu == "po terminie"].sort_values("dni_do_przegladu")
pole(sl, 8.9, 1.8, 4.0, 4.8, "Po terminie:\n" + "\n".join(f"{r.id_pompy}: {-int(r.dni_do_przegladu)} dni" for _, r in po_t.iterrows()),
     13, CIEMNY)

# 4. Top 5
sl = slajd("5 pomp do przeglądu w tym tygodniu", "Kolejność: najpierw ryzyko z modelu, potem przegląd po terminie")
kol = ["Pompa", "Obiekt", "Ryzyko", "Główny sygnał", "Przegląd", "Odbiorcy"]
t = sl.shapes.add_table(len(top) + 1, len(kol), Inches(0.6), Inches(1.8), Inches(12.1), Inches(0.5 * (len(top) + 1))).table
for j, (k, szer) in enumerate(zip(kol, [1.3, 3.2, 1.0, 4.0, 1.5, 1.1])):
    t.columns[j].width = Inches(szer)
    t.cell(0, j).text = k
for i, (_, r) in enumerate(top.iterrows(), 1):
    przeg = f"{-int(r.dni_do_przegladu)} dni po terminie" if r.dni_do_przegladu < 0 else f"za {int(r.dni_do_przegladu)} dni"
    for j, v in enumerate([r.id_pompy, r.obiekt, f"{int(r.ryzyko_proc)} %", r.glowny_sygnal, przeg, f"{int(r.odbiorcy):,}".replace(",", " ")]):
        t.cell(i, j).text = str(v)
for i in range(len(top) + 1):
    for j in range(len(kol)):
        c = t.cell(i, j)
        c.fill.solid()
        c.fill.fore_color.rgb = rgb(KORAL if i == 0 else ("#FFFFFF" if i % 2 else "#FAF6F5"))
        for p in c.text_frame.paragraphs:
            for run in p.runs:
                run.font.size, run.font.name = Pt(13), TRESC
                run.font.color.rgb = rgb("#FFFFFF" if i == 0 else CIEMNY)
                run.font.bold = i == 0
pole(sl, 0.6, 5.6, 12, 1.0, "Model nie steruje pompami — wskazuje, gdzie wysłać brygadę. Decyzję podejmuje kierownik utrzymania ruchu.",
     13, BRAZ)

# 5. Historia miesiąca
sl = slajd(f"Historia miesiąca: {BOHATER}",
           f"Awaria {pd.Timestamp(aw_b.czas_awarii):%d.%m.%Y, godz. %H:%M} — {aw_b.opis.lower()}")
sl.shapes.add_picture(str(png_historia), Inches(0.6), Inches(1.7), width=Inches(8.6))
pole(sl, 9.5, 1.9, 3.4, 4.6,
     f"Koszt: {int(aw_b.koszt_naprawy_zl):,} zł".replace(",", " ") +
     f"\nPrzegląd planowy: ok. {int(aw_b.koszt_planowej_naprawy_szac_zl):,} zł".replace(",", " ") +
     f"\nWyjazd nocny: {'tak' if aw_b.czy_wyjazd_nocny else 'nie'}\nWylanie ścieków: {'tak' if aw_b.czy_wylanie_sciekow else 'nie'}"
     + (f"\n\nModel ostrzegł {int(alarm_b.dni_wyprzedzenia)} dni wcześniej: prąd rósł, a przepływ spadał — "
        "typowy obraz zapchania wirnika." if alarm_b.czy_wykryta else ""), 14, CIEMNY)

# 6. Awarie i koszty
sl = slajd("Awarie i koszty od początku roku",
           f"{fakty['awarie_od_poczatku_roku']} awarii pomp; najczęstsza przyczyna: {fakty['najczestsza_przyczyna']} "
           f"({fakty['liczba_zapchan']}) — szmaty i chusteczki nawilżane w ściekach")
sl.shapes.add_picture(str(png_awarie), Inches(0.6), Inches(1.75), width=Inches(9.0))
pole(sl, 9.9, 1.9, 3.0, 4.6,
     f"Test modelu (VI–XI 2026):\n{fakty['test_modelu_VI_XI_awarie_wskazane_wczesniej']} awarii wskazanych wcześniej, "
     f"średnio {fakty['test_modelu_srednio_dni_przed_awaria']} dni przed awarią.\n\nOgraniczenie: to mało awarii. "
     "W prawdziwym WiK potrzeba 1–2 lat danych SCADA i rzetelnie opisanych przyczyn.", 13, CIEMNY)

nazwa = f"raport_stan_pomp_{OKRES}"
prs.save(TMP / f"{nazwa}.pptx")

# COMMAND ----------

# MAGIC %md ## 5. PDF (te same treści, matplotlib)

# COMMAND ----------


def strona(pdf, tytul, podtytul, rysuj):
    fig = plt.figure(figsize=(13.333, 7.5))
    fig.patches.append(plt.Rectangle((0, 0), 0.0135, 1, transform=fig.transFigure, color=KORAL))
    fig.text(0.045, 0.92, tytul, fontsize=24, fontweight="bold", color=CIEMNY)
    if podtytul:
        fig.text(0.045, 0.875, podtytul, fontsize=13, color=BRAZ)
    fig.text(0.045, 0.03, STOPKA, fontsize=8, color="#999999")
    rysuj(fig)
    pdf.savefig(fig)
    plt.close(fig)


def obraz(fig, png, rect):
    ax = fig.add_axes(rect)
    ax.imshow(plt.imread(png))
    ax.axis("off")


def tekst_pdf(fig, x, y, s, rozmiar=12, kolor=CIEMNY, szer=60):
    import textwrap
    fig.text(x, y, "\n".join(textwrap.fill(l, szer) for l in s.split("\n")), fontsize=rozmiar, color=kolor, va="top",
             linespacing=1.5)


with PdfPages(TMP / f"{nazwa}.pdf") as pdf:
    def s1(fig):
        for i, (w_, o_, k_) in enumerate([(fakty["pompy_wysokie_ryzyko"], "pompy z wysokim ryzykiem", "#FF3621"),
                                          (fakty["przeglady_po_terminie"], "przeglądów po terminie", "#C98A00"),
                                          (fakty["awarie_w_miesiacu"], "awarie pomp w miesiącu", CIEMNY),
                                          (f"{fakty['koszt_awarii_od_poczatku_roku_tys_zl']} tys.", "zł za awarie od pocz. roku", CIEMNY)]):
            fig.text(0.045 + i * 0.235, 0.66, str(w_), fontsize=34, fontweight="bold", color=k_)
            fig.text(0.045 + i * 0.235, 0.62, o_, fontsize=11, color=BRAZ)
        fig.text(0.045, 0.5, "Komentarz", fontsize=13, fontweight="bold", color=KORAL)
        tekst_pdf(fig, 0.045, 0.46, komentarz, 15, CIEMNY, 100)
        fig.text(0.045, 0.12, zrodlo, fontsize=9, color="#999999")
    strona(pdf, f"Stan pomp WiK — {OKRES_NAZWA}", "Przepompownie ścieków i pompownie wody: 26 obiektów, 52 pompy", s1)
    strona(pdf, "Gdzie są problemy", "Kolor = stan najgorszej pompy w obiekcie, wielkość = liczba odbiorców",
           lambda fig: (obraz(fig, png_mapa, [0.03, 0.08, 0.55, 0.76]),
                        tekst_pdf(fig, 0.6, 0.8, "\n".join(f"{r.id_obiektu} ({r.strefa}): {r.pompy_uwagi}"
                                                           for _, r in uwagi.head(12).iterrows()), 10, CIEMNY, 70)))
    strona(pdf, "Przeglądy okresowe wg stref", f"{fakty['przeglady_po_terminie']} po terminie, "
           f"{fakty['przeglady_do_wykonania_w_ciagu_30_dni']} do wykonania w ciągu 30 dni",
           lambda fig: (obraz(fig, png_przeglady, [0.03, 0.1, 0.6, 0.72]),
                        tekst_pdf(fig, 0.68, 0.8, "Po terminie:\n" + "\n".join(
                            f"{r.id_pompy}: {-int(r.dni_do_przegladu)} dni" for _, r in po_t.iterrows()), 12)))

    def s4(fig):
        ax = fig.add_axes([0.045, 0.25, 0.91, 0.55])
        ax.axis("off")
        wiersze = [[r.id_pompy, r.obiekt, f"{int(r.ryzyko_proc)} %", r.glowny_sygnal,
                    f"{-int(r.dni_do_przegladu)} dni po terminie" if r.dni_do_przegladu < 0 else f"za {int(r.dni_do_przegladu)} dni"]
                   for _, r in top.iterrows()]
        tb = ax.table(cellText=wiersze, colLabels=kol[:5], colWidths=[0.09, 0.27, 0.07, 0.4, 0.17], loc="upper left",
                      cellLoc="left")
        tb.auto_set_font_size(False), tb.set_fontsize(11), tb.scale(1, 2.2)
        for (i, j), c in tb.get_celld().items():
            c.set_edgecolor("#EEEEEE")
            if i == 0:
                c.set_facecolor(KORAL), c.get_text().set_color("white"), c.get_text().set_fontweight("bold")
        fig.text(0.045, 0.2, "Model nie steruje pompami — wskazuje, gdzie wysłać brygadę. Decyzję podejmuje kierownik.",
                 fontsize=12, color=BRAZ)
    strona(pdf, "5 pomp do przeglądu w tym tygodniu", "Kolejność: najpierw ryzyko z modelu, potem przegląd po terminie", s4)
    strona(pdf, f"Historia miesiąca: {BOHATER}", f"Awaria {pd.Timestamp(aw_b.czas_awarii):%d.%m.%Y, godz. %H:%M} — {aw_b.opis.lower()}",
           lambda fig: obraz(fig, png_historia, [0.03, 0.08, 0.94, 0.76]))
    strona(pdf, "Awarie i koszty od początku roku", f"{fakty['awarie_od_poczatku_roku']} awarii pomp; najczęstsza przyczyna: "
           f"{fakty['najczestsza_przyczyna']} ({fakty['liczba_zapchan']})",
           lambda fig: (obraz(fig, png_awarie, [0.03, 0.12, 0.68, 0.7]),
                        tekst_pdf(fig, 0.74, 0.78, f"Test modelu (VI–XI 2026): {fakty['test_modelu_VI_XI_awarie_wskazane_wczesniej']} "
                                  f"awarii wskazanych wcześniej, średnio {fakty['test_modelu_srednio_dni_przed_awaria']} dni przed awarią.\n\n"
                                  "Ograniczenie: to mało awarii. W prawdziwym WiK potrzeba 1–2 lat danych SCADA "
                                  "i rzetelnie opisanych przyczyn.", 12, CIEMNY, 38)))

for roz in ("pptx", "pdf"):
    shutil.copy(TMP / f"{nazwa}.{roz}", CEL / f"{nazwa}.{roz}")
    print("Zapisano", CEL / f"{nazwa}.{roz}")
(CEL / f"{nazwa}_komentarz.json").write_text(json.dumps({"komentarz": komentarz, "zrodlo": zrodlo, "fakty": fakty},
                                                       ensure_ascii=False, indent=1), encoding="utf-8")
