-- Warstwa SILVER: dane oczyszczone i otypowane.
-- Co poprawiamy w SCADA: zdublowane godziny (zmiana czasu), -9999 = błąd czujnika → NULL.
-- Dziur w danych (brak łączności) nie wypełniamy: liczba godzin z danymi trafia do gold.

CREATE OR REPLACE TABLE wik_demo.silver.obiekty_pompowe COMMENT 'Obiekty pompowe z ewidencji i GIS' AS
SELECT o.id_obiektu, o.nazwa, o.typ_obiektu, o.strefa, o.ulica, CAST(o.odbiorcy AS INT) AS odbiorcy,
       CAST(o.rok_uruchomienia AS INT) AS rok_uruchomienia, o.czy_zbiornik_retencyjny = 'tak' AS czy_zbiornik_retencyjny,
       CAST(g.szerokosc_geo AS DOUBLE) AS szerokosc_geo, CAST(g.dlugosc_geo AS DOUBLE) AS dlugosc_geo
FROM wik_demo.bronze.ewidencja_obiekty_pompowe o
LEFT JOIN wik_demo.bronze.gis_obiekty_polozenie g USING (id_obiektu);

CREATE OR REPLACE TABLE wik_demo.silver.pompy COMMENT 'Pompy z ewidencji urządzeń' AS
SELECT id_pompy, id_obiektu, typ_pompy, producent, CAST(moc_kw AS DECIMAL(5,1)) AS moc_kw,
       CAST(przeplyw_nominalny_m3h AS INT) AS przeplyw_nominalny_m3h, CAST(prad_nominalny_a AS DECIMAL(5,1)) AS prad_nominalny_a,
       CAST(rok_montazu AS INT) AS rok_montazu, CAST(interwal_przegladu_dni AS INT) AS interwal_przegladu_dni,
       CAST(licznik_godzin_pracy AS INT) AS licznik_godzin_pracy
FROM wik_demo.bronze.ewidencja_pompy;

CREATE OR REPLACE TABLE wik_demo.silver.awarie_pomp COMMENT 'Awarie pomp I 2025 – XI 2026' AS
SELECT nr_awarii, id_pompy, to_timestamp(czas_awarii) AS czas_awarii, to_date(czas_awarii) AS data_awarii, przyczyna, opis,
       CAST(czas_przestoju_h AS INT) AS czas_przestoju_h, czy_wyjazd_nocny = 'tak' AS czy_wyjazd_nocny,
       czy_wylanie_sciekow = 'tak' AS czy_wylanie_sciekow, CAST(koszt_naprawy_zl AS DECIMAL(10,2)) AS koszt_naprawy_zl,
       CAST(koszt_planowej_naprawy_szac_zl AS DECIMAL(10,2)) AS koszt_planowej_naprawy_szac_zl, zrodlo_informacji
FROM wik_demo.bronze.utrzymanie_awarie_pomp;

CREATE OR REPLACE TABLE wik_demo.silver.przeglady_pomp COMMENT 'Przeglądy okresowe pomp' AS
SELECT nr_przegladu, id_pompy, to_date(data_przegladu) AS data_przegladu, typ, wynik,
       CAST(koszt_zl AS DECIMAL(10,2)) AS koszt_zl, brygada
FROM wik_demo.bronze.utrzymanie_przeglady;

CREATE OR REPLACE TABLE wik_demo.silver.pomiary_pomp COMMENT 'Pomiary godzinowe pomp ze SCADA, bez duplikatów; -9999 zamienione na NULL' AS
WITH t AS (
  SELECT to_timestamp(czas) AS czas, id_obiektu, id_pompy,
         CAST(praca_min AS DOUBLE) AS praca_min, CAST(liczba_zalaczen AS INT) AS liczba_zalaczen,
         CAST(prad_a AS DOUBLE) AS prad_a, CAST(przeplyw_m3h AS DOUBLE) AS przeplyw_m3h,
         CAST(drgania_mm_s AS DOUBLE) AS drgania_mm_s, CAST(temp_lozysk_c AS DOUBLE) AS temp_lozysk_c,
         row_number() OVER (PARTITION BY czas, id_pompy ORDER BY _plik) AS nr
  FROM wik_demo.bronze.scada_pomiary_pomp)
SELECT czas, to_date(czas) AS dzien, id_obiektu, id_pompy, praca_min, liczba_zalaczen,
       CASE WHEN prad_a = -9999 THEN NULL ELSE prad_a END AS prad_a,
       CASE WHEN przeplyw_m3h = -9999 THEN NULL ELSE przeplyw_m3h END AS przeplyw_m3h,
       CASE WHEN drgania_mm_s = -9999 THEN NULL ELSE drgania_mm_s END AS drgania_mm_s,
       CASE WHEN temp_lozysk_c = -9999 THEN NULL ELSE temp_lozysk_c END AS temp_lozysk_c,
       coalesce(prad_a = -9999 OR przeplyw_m3h = -9999 OR drgania_mm_s = -9999 OR temp_lozysk_c = -9999, false) AS czy_blad_czujnika
FROM t WHERE nr = 1;
