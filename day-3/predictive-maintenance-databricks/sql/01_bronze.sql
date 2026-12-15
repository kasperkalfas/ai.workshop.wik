-- Warstwa BRONZE: dane surowe z 4 systemów utrzymania ruchu, wszystkie kolumny jako tekst.
-- Źródło: pliki CSV w woluminie /Volumes/wik_demo/bronze/pliki/pompy/<system>/
-- SCADA: jeden plik na miesiąc (eksport dobowy z archiwum pomiarów, zebrany w miesiące).

CREATE OR REPLACE TABLE wik_demo.bronze.ewidencja_obiekty_pompowe COMMENT 'Ewidencja urządzeń: przepompownie ścieków i pompownie wody (surowe)' AS
SELECT *, _metadata.file_path AS _plik, current_timestamp() AS _zaladowano
FROM read_files('/Volumes/wik_demo/bronze/pliki/pompy/ewidencja/obiekty.csv', format => 'csv', header => true, sep => ';', inferSchema => false);

CREATE OR REPLACE TABLE wik_demo.bronze.ewidencja_pompy COMMENT 'Ewidencja urządzeń: pompy z danymi tabliczkowymi i licznikiem godzin (surowe)' AS
SELECT *, _metadata.file_path AS _plik, current_timestamp() AS _zaladowano
FROM read_files('/Volumes/wik_demo/bronze/pliki/pompy/ewidencja/pompy.csv', format => 'csv', header => true, sep => ';', inferSchema => false);

CREATE OR REPLACE TABLE wik_demo.bronze.gis_obiekty_polozenie COMMENT 'GIS: położenie obiektów pompowych (surowe; punkty przybliżone)' AS
SELECT *, _metadata.file_path AS _plik, current_timestamp() AS _zaladowano
FROM read_files('/Volumes/wik_demo/bronze/pliki/pompy/gis/obiekty_polozenie.csv', format => 'csv', header => true, sep => ';', inferSchema => false);

CREATE OR REPLACE TABLE wik_demo.bronze.utrzymanie_awarie_pomp COMMENT 'Utrzymanie ruchu: awarie pomp z przyczyną i kosztem (surowe)' AS
SELECT *, _metadata.file_path AS _plik, current_timestamp() AS _zaladowano
FROM read_files('/Volumes/wik_demo/bronze/pliki/pompy/utrzymanie/awarie_pomp.csv', format => 'csv', header => true, sep => ';', inferSchema => false);

CREATE OR REPLACE TABLE wik_demo.bronze.utrzymanie_przeglady COMMENT 'Utrzymanie ruchu: przeglądy okresowe pomp (surowe)' AS
SELECT *, _metadata.file_path AS _plik, current_timestamp() AS _zaladowano
FROM read_files('/Volumes/wik_demo/bronze/pliki/pompy/utrzymanie/przeglady.csv', format => 'csv', header => true, sep => ';', inferSchema => false);

CREATE OR REPLACE TABLE wik_demo.bronze.scada_pomiary_pomp COMMENT 'SCADA: pomiary godzinowe pomp I 2025 – XI 2026 (surowe; dziury, -9999, zdublowane godziny przy zmianie czasu)' AS
SELECT *, _metadata.file_path AS _plik, current_timestamp() AS _zaladowano
FROM read_files('/Volumes/wik_demo/bronze/pliki/pompy/scada/', format => 'csv', header => true, sep => ';', inferSchema => false);
