# Databricks notebook source
# MAGIC %md
# MAGIC # Ocena dzienna ryzyka pomp (job codziennie o 6:00)
# MAGIC
# MAGIC 1. Liczy cechy z najnowszych pomiarów SCADA.
# MAGIC 2. Bierze model z aliasem `produkcja` z rejestru Unity Catalog.
# MAGIC 3. Zapisuje ryzyko każdej pompy i status do mapy: **Wysokie ryzyko**, **Przegląd po terminie**,
# MAGIC    **Przegląd w ciągu 30 dni**, **OK**.
# MAGIC 4. Dla okresu czerwiec–listopad 2026 sprawdza, które awarie model wskazałby z wyprzedzeniem.
# MAGIC
# MAGIC Model niczym nie steruje — tylko podpowiada, gdzie wysłać brygadę na przegląd.

# COMMAND ----------

# MAGIC %pip install -q --upgrade "mlflow[databricks]>=3.4"
# MAGIC %restart_python

# COMMAND ----------

import os

os.environ["MLFLOW_USE_DATABRICKS_SDK_MODEL_ARTIFACTS_REPO_FOR_UC"] = "true"
import mlflow
import pandas as pd

from cechy_pomp import CECHY, glowny_sygnal, policz_cechy

KATALOG = "wik_demo"
G = f"{KATALOG}.gold"
MODEL = f"{G}.model_ryzyka_pomp"
PROG = 0.5  # ryzyko ≥ 50 % → alarm „wysokie ryzyko”
OD = "2026-06-01"
DZIS = pd.Timestamp("2026-11-30")  # stan danych
mlflow.set_registry_uri("databricks-uc")
model = mlflow.sklearn.load_model(f"models:/{MODEL}@produkcja")
wersja = mlflow.MlflowClient().get_model_version_by_alias(MODEL, "produkcja").version

# COMMAND ----------

dzien = spark.table(f"{G}.fakt_pompy_dzien").toPandas()
awarie = spark.table(f"{G}.fakt_awarie_pomp").select("nr_awarii", "id_pompy", "data_awarii", "przyczyna").toPandas()
awarie["data_awarii"] = pd.to_datetime(awarie["data_awarii"])

c = policz_cechy(dzien)
c = c[c.dzien >= OD].copy()
c["ryzyko"] = model.predict_proba(c[CECHY])[:, 1].round(3)
# Przez 10 dni po naprawie średnie z 7 dni pamiętają jeszcze stan sprzed awarii — nie alarmujemy.
c["po_naprawie"] = False
for _, a in awarie.iterrows():
    m = (c.id_pompy == a.id_pompy) & (c.dzien >= a.data_awarii) & (c.dzien < a.data_awarii + pd.Timedelta(days=10))
    c.loc[m, "po_naprawie"] = True
c["alarm"] = (c.ryzyko >= PROG) & ~c.po_naprawie
c["glowny_sygnal"] = c.apply(glowny_sygnal, axis=1)
c["wersja_modelu"] = int(wersja)

(spark.createDataFrame(c[["id_pompy", "dzien", "ryzyko", "alarm", "po_naprawie", "glowny_sygnal", "wersja_modelu"] + CECHY])
 .write.mode("overwrite").option("overwriteSchema", "true").saveAsTable(f"{G}.ryzyko_pomp_dzien"))
spark.sql(f"COMMENT ON TABLE {G}.ryzyko_pomp_dzien IS 'Ryzyko awarii w ciągu 14 dni dla każdej pompy dzień po dniu od 1.06.2026 (model z aliasem produkcja)'")

# COMMAND ----------

# MAGIC %md ## Alarmy i ich ocena: czy po alarmie przyszła awaria?

# COMMAND ----------

alarmy = []
for pid, x in c[c.alarm].sort_values("dzien").groupby("id_pompy"):
    start, poprz = None, None
    for d in x.dzien:
        if start is None or (d - poprz).days > 3:
            if start is not None:
                alarmy.append((pid, start, poprz))
            start = d
        poprz = d
    alarmy.append((pid, start, poprz))

wiersze = []
for i, (pid, od, do) in enumerate(sorted(alarmy, key=lambda a: a[1]), 1):
    a = awarie[(awarie.id_pompy == pid) & (awarie.data_awarii > od) & (awarie.data_awarii <= od + pd.Timedelta(days=21))]
    if len(a):
        ocena, nr, wyprz = "trafny", a.iloc[0].nr_awarii, (a.iloc[0].data_awarii - od).days
    elif od > DZIS - pd.Timedelta(days=21):
        ocena, nr, wyprz = "w toku", None, None
    else:
        ocena, nr, wyprz = "fałszywy", None, None
    wiersze.append({"nr_alarmu": f"AL-{i:03d}", "id_pompy": pid, "data_alarmu": od.date(), "ostatni_dzien_alarmu": do.date(),
                    "ocena": ocena, "nr_awarii": nr, "dni_przed_awaria": wyprz})
al = pd.DataFrame(wiersze)
spark.createDataFrame(al).write.mode("overwrite").option("overwriteSchema", "true").saveAsTable(f"{G}.alarmy_modelu")
spark.sql(f"COMMENT ON TABLE {G}.alarmy_modelu IS 'Alarmy modelu od 1.06.2026: trafny = awaria w ciągu 21 dni od alarmu; w toku = za wcześnie, by ocenić'")

ocena = awarie[awarie.data_awarii >= pd.Timestamp(OD) + pd.Timedelta(days=7)].copy()
pierwsze = al.dropna(subset=["nr_awarii"]).groupby("nr_awarii").data_alarmu.min() if len(al) else pd.Series(dtype=object)
ocena["pierwszy_alarm"] = pd.to_datetime(ocena.nr_awarii.map(pierwsze))
ocena["czy_wykryta"] = ocena.pierwszy_alarm.notna()
ocena["dni_wyprzedzenia"] = (ocena.data_awarii - ocena.pierwszy_alarm).dt.days
ocena["data_awarii"] = ocena.data_awarii.dt.date
spark.createDataFrame(ocena).write.mode("overwrite").option("overwriteSchema", "true").saveAsTable(f"{G}.ocena_modelu_awarie")
spark.sql(f"COMMENT ON TABLE {G}.ocena_modelu_awarie IS 'Awarie VI–XI 2026: czy model ostrzegł i ile dni wcześniej (test na danych, których model nie widział)'")
print(f"Awarie VI–XI: {len(ocena)}, wykryte: {ocena.czy_wykryta.sum()}, średnio {ocena.dni_wyprzedzenia.mean():.1f} dni wcześniej")
print(al.ocena.value_counts().to_dict())

# COMMAND ----------

# MAGIC %md ## Stan na dziś: pompy i obiekty do mapy

# COMMAND ----------

dzis = c[c.dzien == DZIS][["id_pompy", "ryzyko", "alarm", "glowny_sygnal"]]
spark.createDataFrame(dzis).createOrReplaceTempView("dzis")
spark.sql(f"""
CREATE OR REPLACE TABLE {G}.ryzyko_pomp COMMENT 'Stan pomp na 30.11.2026: ryzyko z modelu, przegląd i status do mapy' AS
SELECT p.id_pompy, p.id_obiektu, p.nazwa_obiektu, p.typ_obiektu, p.strefa, p.odbiorcy, p.producent, p.wiek_lat,
       coalesce(d.ryzyko, 0) AS ryzyko, round(coalesce(d.ryzyko, 0) * 100) AS ryzyko_proc,
       coalesce(d.glowny_sygnal, 'pompa nie pracowała') AS glowny_sygnal,
       p.ostatni_przeglad, p.termin_przegladu, p.dni_do_przegladu, p.status_przegladu,
       p.liczba_awarii_2025_2026, p.ostatnia_awaria,
       CASE WHEN coalesce(d.ryzyko, 0) >= {PROG} THEN 'Wysokie ryzyko'
            WHEN p.status_przegladu = 'po terminie' THEN 'Przegląd po terminie'
            WHEN p.status_przegladu = 'w ciągu 30 dni' THEN 'Przegląd w ciągu 30 dni'
            ELSE 'OK' END AS status,
       CASE WHEN coalesce(d.ryzyko, 0) >= {PROG} THEN 1 WHEN p.status_przegladu = 'po terminie' THEN 2
            WHEN p.status_przegladu = 'w ciągu 30 dni' THEN 3 ELSE 4 END AS priorytet,
       DATE'2026-11-30' AS stan_na
FROM {G}.dim_pompa p LEFT JOIN dzis d USING (id_pompy)""")

spark.sql(f"""
CREATE OR REPLACE VIEW {G}.v_stan_obiektow COMMENT 'Obiekty pompowe na mapie: status najgorszej pompy, liczba pomp w złym stanie' AS
WITH n AS (SELECT id_obiektu, min(priorytet) AS priorytet, max(ryzyko_proc) AS max_ryzyko_proc,
                  concat_ws(', ', collect_list(CASE WHEN priorytet < 4 THEN concat(id_pompy, ': ', status) END)) AS pompy_uwagi
           FROM {G}.ryzyko_pomp GROUP BY id_obiektu)
SELECT o.id_obiektu, o.nazwa, o.typ_obiektu, o.strefa, o.ulica, o.odbiorcy, o.szerokosc_geo, o.dlugosc_geo,
       element_at(array('Wysokie ryzyko', 'Przegląd po terminie', 'Przegląd w ciągu 30 dni', 'OK'), n.priorytet) AS status,
       n.max_ryzyko_proc, nullif(n.pompy_uwagi, '') AS pompy_uwagi
FROM {G}.dim_obiekt_pompowy o JOIN n USING (id_obiektu)""")

display(spark.sql(f"SELECT status, count(*) AS pompy FROM {G}.ryzyko_pomp GROUP BY status ORDER BY min(priorytet)"))
display(spark.sql(f"SELECT id_pompy, nazwa_obiektu, ryzyko_proc, glowny_sygnal, status_przegladu FROM {G}.ryzyko_pomp WHERE priorytet = 1 ORDER BY ryzyko DESC"))
