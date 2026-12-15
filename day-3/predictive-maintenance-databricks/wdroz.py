"""Wdraża pokaz „Przewidywanie awarii pomp WiK” do Databricks (katalog wik_demo, obok hurtowni z Dnia 2).

Uruchomienie:  python wdroz.py [--profil cloudkasper] [--bez-plikow] [--bez-notatnikow]
Wymaga:        pip install databricks-sdk; profil w ~/.databrickscfg; najpierw python generuj_dane.py

Kroki:
 1) wysłanie CSV z dane/pompy/ do woluminu /Volumes/wik_demo/bronze/pliki/pompy/
 2) sql/01_bronze.sql, 02_silver.sql, 03_gold.sql na SQL warehouse
 3) notatniki do folderu wik-utrzymanie-ruchu-pomp w workspace
 4) jednorazowe uruchomienie notatników 01 (model), 02 (ocena dzienna), 03 (raport) na serverless
 5) dwa joby z harmonogramem (wstrzymanym): ocena codziennie 6:00, raport 1. dnia miesiąca 7:00
Skrypt można uruchamiać wielokrotnie.
"""
import argparse
import base64
import re
import sys
import time
from pathlib import Path

from databricks.sdk import WorkspaceClient
from databricks.sdk.service import jobs
from databricks.sdk.service.sql import StatementState
from databricks.sdk.service.workspace import ImportFormat, Language

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
KATALOG = "wik_demo"

ap = argparse.ArgumentParser()
ap.add_argument("--profil", default="cloudkasper")
ap.add_argument("--bez-plikow", action="store_true", help="nie wysyłaj ponownie CSV")
ap.add_argument("--bez-sql", action="store_true", help="nie przebudowuj tabel bronze/silver/gold")
ap.add_argument("--bez-notatnikow", action="store_true", help="nie uruchamiaj notatników")
ap.add_argument("--tylko", nargs="*", help="uruchom tylko te notatniki, np. --tylko 03_raport_zarzad")
args = ap.parse_args()

w = WorkspaceClient(profile=args.profil)
wh = next(iter(w.warehouses.list()))
me = w.current_user.me().user_name
FOLDER = f"/Users/{me}/wik-utrzymanie-ruchu-pomp"  # bez polskich znaków i półpauzy: joby ich nie przyjmują
host = w.config.host.rstrip("/")
print(f"Warehouse: {wh.name}; folder: {FOLDER}")


def sql(stmt):
    r = w.statement_execution.execute_statement(warehouse_id=wh.id, statement=stmt, wait_timeout="50s")
    while r.status.state in (StatementState.PENDING, StatementState.RUNNING):
        time.sleep(2)
        r = w.statement_execution.get_statement(r.statement_id)
    if r.status.state != StatementState.SUCCEEDED:
        raise RuntimeError(f"{r.status.state}: {r.status.error.message if r.status.error else ''}\n{stmt[:300]}")
    return r


def polecenia(plik):
    tekst = "\n".join(l for l in plik.read_text(encoding="utf-8").splitlines() if not l.strip().startswith("--"))
    return [p.strip() for p in re.split(r";\s*\n", tekst) if p.strip()]


sql(f"CREATE CATALOG IF NOT EXISTS {KATALOG}")
for s in ("bronze", "silver", "gold"):
    sql(f"CREATE SCHEMA IF NOT EXISTS {KATALOG}.{s}")
sql(f"CREATE VOLUME IF NOT EXISTS {KATALOG}.bronze.pliki")
sql(f"CREATE VOLUME IF NOT EXISTS {KATALOG}.gold.raporty COMMENT 'Raporty generowane automatycznie (PPTX, PDF)'")

# 1) pliki
if not args.bez_plikow:
    for f in sorted((HERE / "dane" / "pompy").rglob("*.csv")):
        cel = f"/Volumes/{KATALOG}/bronze/pliki/pompy/{f.relative_to(HERE / 'dane' / 'pompy').as_posix()}"
        with f.open("rb") as fh:
            w.files.upload(cel, fh, overwrite=True)
        print(f"  wysłano {cel}")

# 2) SQL
if not args.bez_sql:
    for plik in sorted((HERE / "sql").glob("*.sql")):
        print(f"== {plik.name}")
        for p in polecenia(plik):
            t = time.time()
            sql(p)
            nazwa = re.search(r"(TABLE|VIEW)\s+(IF NOT EXISTS\s+)?([\w.]+)", p)
            print(f"  {nazwa.group(3) if nazwa else p[:60]}  ({time.time() - t:.0f} s)")

# 3) notatniki
w.workspace.mkdirs(FOLDER)
for f in sorted((HERE / "notatniki").glob("*.py")):
    notatnik = f.read_text(encoding="utf-8").startswith("# Databricks notebook source")
    cel = f"{FOLDER}/{f.stem if notatnik else f.name}"
    tresc = base64.b64encode(f.read_bytes()).decode()
    if notatnik:
        w.workspace.import_(cel, content=tresc, format=ImportFormat.SOURCE, language=Language.PYTHON, overwrite=True)
    else:  # zwykły moduł Pythona importowany przez notatniki
        w.workspace.import_(cel, content=tresc, format=ImportFormat.AUTO, overwrite=True)
    print(f"  zaimportowano {cel}")


def uruchom(nazwa):
    print(f"== uruchamiam {nazwa} (serverless)")
    t = time.time()
    run = w.jobs.submit(run_name=f"WiK pompy – {nazwa}", tasks=[jobs.SubmitTask(
        task_key="zadanie", notebook_task=jobs.NotebookTask(notebook_path=f"{FOLDER}/{nazwa}"))]).result(
        timeout=__import__("datetime").timedelta(minutes=40))
    stan = run.state.result_state
    print(f"  {stan} po {time.time() - t:.0f} s  {run.run_page_url}")
    if stan != jobs.RunResultState.SUCCESS:
        out = w.jobs.get_run_output(run.tasks[0].run_id)
        raise RuntimeError(f"{nazwa}: {out.error}\n{out.error_trace}")


# 4) uruchomienie
if not args.bez_notatnikow:
    for nazwa in args.tylko or ["01_model_ryzyka_pomp", "02_ocena_dzienna", "03_raport_zarzad"]:
        uruchom(nazwa)

# 5) joby z harmonogramem (wstrzymane: dane są statyczne, harmonogram pokazujemy na szkoleniu)
JOBY = [("WiK – ocena ryzyka pomp (codziennie 6:00)", "02_ocena_dzienna", "0 0 6 * * ?"),
        ("WiK – raport stanu pomp dla zarządu (1. dnia miesiąca 7:00)", "03_raport_zarzad", "0 0 7 1 * ?")]
istniejace = {j.settings.name: j.job_id for j in w.jobs.list()}
for nazwa, notatnik, cron in JOBY:
    ustawienia = dict(
        name=nazwa,
        tasks=[jobs.Task(task_key=notatnik, notebook_task=jobs.NotebookTask(notebook_path=f"{FOLDER}/{notatnik}"))],
        schedule=jobs.CronSchedule(quartz_cron_expression=cron, timezone_id="Europe/Warsaw",
                                   pause_status=jobs.PauseStatus.PAUSED),
        tags={"projekt": "wik-szkolenie", "dzien": "3"})
    if nazwa in istniejace:
        w.jobs.reset(istniejace[nazwa], jobs.JobSettings(**ustawienia))
        jid = istniejace[nazwa]
    else:
        jid = w.jobs.create(**ustawienia).job_id
    print(f"Job: {nazwa}\n  {host}/jobs/{jid}")
