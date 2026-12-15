-- Warstwa GOLD: utrzymanie ruchu pomp. Stan danych: 30.11.2026.
-- Tabele z modelu (ryzyko_pomp, ryzyko_pomp_dzien, alarmy_modelu, ocena_modelu_awarie) i widoki
-- v_stan_pomp / v_stan_obiektow tworzą notatniki 01 i 02.

CREATE OR REPLACE TABLE wik_demo.gold.dim_obiekt_pompowy COMMENT 'Obiekty pompowe: przepompownie ścieków (PS) i pompownie wody (PW) z położeniem' AS
SELECT * FROM wik_demo.silver.obiekty_pompowe;

CREATE OR REPLACE TABLE wik_demo.gold.fakt_awarie_pomp COMMENT 'Awarie pomp I 2025 – XI 2026: jedna awaria = jeden wiersz' AS
SELECT a.*, date_trunc('MONTH', a.data_awarii) AS miesiac, year(a.data_awarii) AS rok,
       a.koszt_naprawy_zl - a.koszt_planowej_naprawy_szac_zl AS nadwyzka_kosztu_zl,
       o.id_obiektu, o.nazwa AS nazwa_obiektu, o.typ_obiektu, o.strefa, o.odbiorcy
FROM wik_demo.silver.awarie_pomp a
JOIN wik_demo.silver.pompy p USING (id_pompy)
JOIN wik_demo.silver.obiekty_pompowe o ON o.id_obiektu = p.id_obiektu;

CREATE OR REPLACE TABLE wik_demo.gold.fakt_przeglady_pomp COMMENT 'Przeglądy okresowe pomp' AS
SELECT r.*, p.id_obiektu, o.strefa
FROM wik_demo.silver.przeglady_pomp r
JOIN wik_demo.silver.pompy p USING (id_pompy)
JOIN wik_demo.silver.obiekty_pompowe o ON o.id_obiektu = p.id_obiektu;

CREATE OR REPLACE TABLE wik_demo.gold.dim_pompa COMMENT 'Pompy z ewidencji, obiekt, strefa i stan przeglądu na 30.11.2026' AS
WITH ost AS (SELECT id_pompy, max(data_przegladu) AS ostatni_przeglad FROM wik_demo.silver.przeglady_pomp GROUP BY id_pompy),
aw AS (SELECT id_pompy, count(*) AS liczba_awarii, max(data_awarii) AS ostatnia_awaria FROM wik_demo.silver.awarie_pomp GROUP BY id_pompy)
SELECT p.*, 2026 - p.rok_montazu AS wiek_lat, o.nazwa AS nazwa_obiektu, o.typ_obiektu, o.strefa, o.ulica, o.odbiorcy,
       ost.ostatni_przeglad, date_add(ost.ostatni_przeglad, p.interwal_przegladu_dni) AS termin_przegladu,
       datediff(date_add(ost.ostatni_przeglad, p.interwal_przegladu_dni), DATE'2026-11-30') AS dni_do_przegladu,
       CASE WHEN date_add(ost.ostatni_przeglad, p.interwal_przegladu_dni) < DATE'2026-11-30' THEN 'po terminie'
            WHEN date_add(ost.ostatni_przeglad, p.interwal_przegladu_dni) <= DATE'2026-12-30' THEN 'w ciągu 30 dni'
            ELSE 'w terminie' END AS status_przegladu,
       coalesce(aw.liczba_awarii, 0) AS liczba_awarii_2025_2026, aw.ostatnia_awaria
FROM wik_demo.silver.pompy p
JOIN wik_demo.silver.obiekty_pompowe o USING (id_obiektu)
LEFT JOIN ost USING (id_pompy)
LEFT JOIN aw USING (id_pompy);

-- Dzienne podsumowanie pomiarów: średnie liczone tylko z godzin, w których pompa pracowała > 5 min.
-- Czujnik drgań „zamrożony” (ten sam odczyt przez cały dzień) → drgania_sr = NULL i flaga.
CREATE OR REPLACE TABLE wik_demo.gold.fakt_pompy_dzien COMMENT 'Pomiary SCADA pomp dzień po dniu: praca, załączenia, prąd, przepływ, drgania, temperatura' AS
WITH d AS (
  SELECT id_pompy, dzien, count(*) AS godziny_z_danymi, sum(praca_min) / 60 AS praca_h, sum(liczba_zalaczen) AS liczba_zalaczen,
         avg(CASE WHEN praca_min > 5 THEN prad_a END) AS prad_sr_a,
         avg(CASE WHEN praca_min > 5 THEN przeplyw_m3h END) AS przeplyw_sr_m3h,
         avg(CASE WHEN praca_min > 5 THEN drgania_mm_s END) AS drgania_sr,
         max(CASE WHEN praca_min > 5 THEN drgania_mm_s END) AS drgania_max,
         avg(CASE WHEN praca_min > 5 THEN temp_lozysk_c END) AS temp_lozysk_sr_c,
         count(CASE WHEN praca_min > 5 AND drgania_mm_s IS NOT NULL THEN 1 END) >= 3
           AND stddev_samp(CASE WHEN praca_min > 5 THEN drgania_mm_s END) = 0 AS czujnik_drgan_zamrozony,
         sum(CAST(czy_blad_czujnika AS INT)) AS liczba_bledow_czujnikow
  FROM wik_demo.silver.pomiary_pomp GROUP BY id_pompy, dzien)
SELECT d.id_pompy, p.id_obiektu, o.strefa, d.dzien, date_trunc('MONTH', d.dzien) AS miesiac,
       d.godziny_z_danymi, round(d.praca_h, 2) AS praca_h, d.liczba_zalaczen,
       round(d.prad_sr_a, 2) AS prad_sr_a, round(d.przeplyw_sr_m3h, 1) AS przeplyw_sr_m3h,
       CASE WHEN d.czujnik_drgan_zamrozony THEN NULL ELSE round(d.drgania_sr, 3) END AS drgania_sr_mm_s,
       CASE WHEN d.czujnik_drgan_zamrozony THEN NULL ELSE round(d.drgania_max, 2) END AS drgania_max_mm_s,
       round(d.temp_lozysk_sr_c, 2) AS temp_lozysk_sr_c,
       round(d.prad_sr_a / d.przeplyw_sr_m3h * 100, 2) AS prad_na_100m3h,
       coalesce(d.czujnik_drgan_zamrozony, false) AS czujnik_drgan_zamrozony, d.liczba_bledow_czujnikow,
       d.godziny_z_danymi < 24 AS czy_brak_danych
FROM d JOIN wik_demo.silver.pompy p USING (id_pompy) JOIN wik_demo.silver.obiekty_pompowe o ON o.id_obiektu = p.id_obiektu;
