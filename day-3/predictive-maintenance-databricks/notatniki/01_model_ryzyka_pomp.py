# Databricks notebook source
# MAGIC %md
# MAGIC # Model ryzyka awarii pomp WiK
# MAGIC
# MAGIC **Pytanie biznesowe:** która pompa ulegnie awarii w ciągu najbliższych 14 dni?
# MAGIC
# MAGIC **Dane:** warstwa gold hurtowni `wik_demo`: pomiary SCADA dzień po dniu (`fakt_pompy_dzien`)
# MAGIC i rejestr awarii (`fakt_awarie_pomp`). Dane są fikcyjne.
# MAGIC
# MAGIC **Pomysł:** każdą pompę porównujemy z nią samą. Jeśli w ostatnich 7 dniach prąd, drgania
# MAGIC albo temperatura odbiegają od jej normalnego stanu, model to zauważa.
# MAGIC
# MAGIC **Uczciwy test:** model uczymy na danych do maja 2026, a sprawdzamy na czerwcu–listopadzie 2026,
# MAGIC których „nie widział”. Tak, jakby działał od czerwca.

# COMMAND ----------

# MAGIC %pip install -q --upgrade "mlflow[databricks]>=3.4"
# MAGIC %restart_python

# COMMAND ----------

import os

os.environ["MLFLOW_USE_DATABRICKS_SDK_MODEL_ARTIFACTS_REPO_FOR_UC"] = "true"
import mlflow
import pandas as pd
from mlflow.models import infer_signature
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import average_precision_score, roc_auc_score

from cechy_pomp import CECHY, dodaj_etykiete, policz_cechy

KATALOG = "wik_demo"
MODEL = f"{KATALOG}.gold.model_ryzyka_pomp"
POCZATEK_TESTU = "2026-06-01"
me = spark.sql("SELECT current_user()").first()[0]
mlflow.set_registry_uri("databricks-uc")
mlflow.set_experiment(f"/Users/{me}/wik_ryzyko_pomp")

# COMMAND ----------

# MAGIC %md ## Krok 1. Cechy: jak pompa pracuje w porównaniu z własną normą

# COMMAND ----------

dzien = spark.table(f"{KATALOG}.gold.fakt_pompy_dzien").toPandas()
awarie = spark.table(f"{KATALOG}.gold.fakt_awarie_pomp").select("id_pompy", "data_awarii", "przyczyna").toPandas()
cechy = dodaj_etykiete(policz_cechy(dzien), awarie)
print(f"{len(cechy):,} dni pracy pomp, w tym {cechy.awaria_w_14_dni.sum()} dni „przed awarią”")
spark.createDataFrame(cechy).write.mode("overwrite").option("overwriteSchema", "true") \
    .saveAsTable(f"{KATALOG}.gold.cechy_pomp")
spark.sql(f"COMMENT ON TABLE {KATALOG}.gold.cechy_pomp IS 'Cechy do modelu: pompa × dzień, sygnały względem własnej normy pompy i etykieta awaria_w_14_dni'")
display(cechy[cechy.id_pompy == "PS-07/1"].tail(25))

# COMMAND ----------

# MAGIC %md ## Krok 2. Uczenie i test na danych, których model nie widział

# COMMAND ----------

ucz = cechy[cechy.dzien < POCZATEK_TESTU]
test = cechy[cechy.dzien >= POCZATEK_TESTU]
parametry = dict(max_depth=3, max_iter=200, learning_rate=0.05, random_state=42)

with mlflow.start_run(run_name="gradient_boosting_14_dni") as run:
    model = HistGradientBoostingClassifier(**parametry).fit(ucz[CECHY], ucz.awaria_w_14_dni)
    p = model.predict_proba(test[CECHY])[:, 1]
    metryki = {"auc_test": roc_auc_score(test.awaria_w_14_dni, p),
               "avg_precision_test": average_precision_score(test.awaria_w_14_dni, p),
               "dni_uczenie": len(ucz), "dni_test": len(test),
               "awarie_w_uczeniu": int(awarie[awarie.data_awarii < pd.Timestamp(POCZATEK_TESTU).date()].shape[0]),
               "awarie_w_tescie": int(awarie[awarie.data_awarii >= pd.Timestamp(POCZATEK_TESTU).date()].shape[0])}
    mlflow.log_params(parametry | {"horyzont_dni": 14, "poczatek_testu": POCZATEK_TESTU, "cechy": ", ".join(CECHY)})
    mlflow.log_metrics(metryki)
    mlflow.sklearn.log_model(model, name="model", registered_model_name=MODEL,
                             signature=infer_signature(ucz[CECHY], model.predict_proba(ucz[CECHY])[:, 1]),
                             input_example=ucz[CECHY].head(3))
print(metryki)

# COMMAND ----------

# MAGIC %md ## Krok 3. Model w rejestrze Unity Catalog z aliasem `produkcja`
# MAGIC
# MAGIC Ocena dzienna (notatnik 02) zawsze bierze wersję z aliasem `produkcja`. Nowy model trafia
# MAGIC do produkcji dopiero wtedy, gdy człowiek przesunie alias — to jest nadzór nad AI w praktyce.

# COMMAND ----------

from mlflow import MlflowClient

klient = MlflowClient()
wersja = max(int(v.version) for v in klient.search_model_versions(f"name='{MODEL}'"))
klient.set_registered_model_alias(MODEL, "produkcja", wersja)
klient.update_registered_model(MODEL, description=(
    "Ryzyko awarii pompy w ciągu 14 dni (0–1) z dziennych pomiarów SCADA względem normy pompy. "
    "Model tylko podpowiada przegląd — o pracy pomp decyduje człowiek. Dane fikcyjne (szkolenie WiK)."))
print(f"{MODEL} wersja {wersja} → alias produkcja")
