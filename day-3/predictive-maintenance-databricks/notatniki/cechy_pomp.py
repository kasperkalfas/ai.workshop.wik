"""Cechy do modelu ryzyka awarii pomp: wspólne dla notatnika 01 (uczenie) i 02 (ocena dzienna).

Pomysł: każdą pompę porównujemy z nią samą. Średnia z ostatnich 7 dni dzielona przez „normalny
stan” tej pompy, czyli średnią z 60 dni zakończonych 15 dni wcześniej. Wartość 1,00 = jak zwykle,
1,30 = o 30 % więcej niż zwykle. Dla temperatury liczymy różnicę w °C.
"""
import numpy as np
import pandas as pd

SYGNALY = {  # kolumna w gold.fakt_pompy_dzien -> krótka nazwa
    "prad_sr_a": "prad", "przeplyw_sr_m3h": "przeplyw", "drgania_sr_mm_s": "drgania",
    "temp_lozysk_sr_c": "temp", "zalaczenia_na_h": "zalaczenia", "prad_na_100m3h": "prad_na_m3",
}
CECHY = ["prad_wzgl", "przeplyw_wzgl", "drgania_wzgl", "temp_roznica_c", "zalaczenia_wzgl", "prad_na_m3_wzgl",
         "drgania_trend"]
HORYZONT_DNI = 14  # „awaria w ciągu 14 dni”


def policz_cechy(dzien: pd.DataFrame) -> pd.DataFrame:
    """dzien: wiersze z gold.fakt_pompy_dzien (id_pompy, dzien, praca_h, liczba_zalaczen, sygnały)."""
    df = dzien.copy()
    df["dzien"] = pd.to_datetime(df["dzien"])
    df["zalaczenia_na_h"] = df["liczba_zalaczen"] / df["praca_h"].replace(0, np.nan)
    wyniki = []
    for pid, x in df.sort_values("dzien").groupby("id_pompy"):
        x = x.set_index("dzien").asfreq("D")
        x["id_pompy"] = pid
        for kol, krotko in SYGNALY.items():
            s = x[kol].astype(float)
            ost7 = s.rolling(7, min_periods=4).mean()
            norma = s.shift(15).rolling(60, min_periods=30).mean()
            if krotko == "temp":
                x["temp_roznica_c"] = ost7 - norma
            else:
                x[f"{krotko}_wzgl"] = ost7 / norma
        d = x["drgania_sr_mm_s"].astype(float)
        x["drgania_trend"] = d.rolling(7, min_periods=4).mean() / d.shift(7).rolling(7, min_periods=4).mean()
        wyniki.append(x.reset_index())
    out = pd.concat(wyniki, ignore_index=True)
    out = out[out["praca_h"].fillna(0) > 0].dropna(subset=["prad_wzgl", "drgania_wzgl"])
    return out[["id_pompy", "dzien", "praca_h"] + CECHY]


def dodaj_etykiete(cechy: pd.DataFrame, awarie: pd.DataFrame) -> pd.DataFrame:
    """awaria_w_14_dni = 1, jeśli pompa ulegnie awarii w ciągu następnych 14 dni."""
    c = cechy.copy()
    c["awaria_w_14_dni"] = 0
    for _, a in awarie.iterrows():
        d = pd.Timestamp(a["data_awarii"])
        m = (c["id_pompy"] == a["id_pompy"]) & (c["dzien"] < d) & (c["dzien"] >= d - pd.Timedelta(days=HORYZONT_DNI))
        c.loc[m, "awaria_w_14_dni"] = 1
    return c


def glowny_sygnal(r) -> str:
    """Najbardziej odstający sygnał, opisany po ludzku (do tabeli „do przeglądu” i raportu)."""
    kandydaci = []
    if pd.notna(r.drgania_wzgl) and r.drgania_wzgl > 1.2:
        kandydaci.append(((r.drgania_wzgl - 1) / 0.2, f"drgania +{(r.drgania_wzgl - 1) * 100:.0f} % (7 dni)"))
    if pd.notna(r.temp_roznica_c) and r.temp_roznica_c > 3:
        kandydaci.append((r.temp_roznica_c / 3, f"temperatura łożysk +{r.temp_roznica_c:.0f} °C"))
    if pd.notna(r.prad_na_m3_wzgl) and r.prad_na_m3_wzgl > 1.1:
        kandydaci.append(((r.prad_na_m3_wzgl - 1) / 0.1,
                          f"prąd na m³ +{(r.prad_na_m3_wzgl - 1) * 100:.0f} %, przepływ "
                          f"{(r.przeplyw_wzgl - 1) * 100:+.0f} % (możliwe zapchanie)"))
    if pd.notna(r.zalaczenia_wzgl) and r.zalaczenia_wzgl > 1.25:
        kandydaci.append(((r.zalaczenia_wzgl - 1) / 0.25, f"załączenia na godzinę +{(r.zalaczenia_wzgl - 1) * 100:.0f} %"))
    if pd.notna(r.prad_wzgl) and r.prad_wzgl > 1.1:
        kandydaci.append(((r.prad_wzgl - 1) / 0.1, f"prąd silnika +{(r.prad_wzgl - 1) * 100:.0f} %"))
    return max(kandydaci)[1] if kandydaci else "bez wyraźnych odchyleń"
