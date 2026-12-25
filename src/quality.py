"""Data quality rules (owner: Samra Almas). Used by notebook 07 to set the
quality flag and by notebook 08 to measure quality before and after cleaning."""
import numpy as np
import pandas as pd

from src.config import EXPECTED_DAYS

# If model and station mean temperature differ by more than this, the station value is doubtful
OUTLIER_C = 8.0


def consistency_violations(df, prefix):
    """Count rows that break each simple rule for one source ('om' or 'st')."""
    tmin, tmean, tmax, rain = (df[f"{prefix}_{c}"] for c in ("tmin", "tmean", "tmax", "precip"))
    return {
        "tmin > tmean": int((tmin > tmean).sum()),
        "tmean > tmax": int((tmean > tmax).sum()),
        "tmin > tmax": int((tmin > tmax).sum()),
        "negative rain": int((rain < 0).sum()),
        "duplicate city-day": int(df.duplicated(["istat_code", "date"]).sum()),
    }


def completeness(df, n_cities):
    """Share of expected values that are present, per column."""
    expected = n_cities * EXPECTED_DAYS
    cols = [c for c in df.columns if c.startswith(("om_", "st_"))]
    return pd.Series({c: df[c].notna().sum() / expected for c in cols}).round(4)


def quality_flag(df):
    """One flag per row, most serious first. Values are kept, never invented."""
    flag = np.full(len(df), "ok", dtype=object)
    no_station = df["station_id"].isna() if "station_id" in df else df["st_tmean"].isna()
    st_missing = df["st_tmean"].isna()
    broken = (df["st_tmin"] > df["st_tmax"]) | (df["st_tmean"] > df["st_tmax"]) | \
             (df["st_tmin"] > df["st_tmean"]) | (df["st_precip"] < 0)
    outlier = (df["st_tmean"] - df["om_tmean"]).abs() > OUTLIER_C
    # lowest priority first, so later lines overwrite
    flag[outlier.fillna(False).to_numpy()] = "station_outlier"
    flag[broken.fillna(False).to_numpy()] = "station_rule_broken"
    flag[st_missing.to_numpy()] = "station_missing"
    flag[no_station.to_numpy()] = "no_station"
    return flag


def accuracy(df):
    """Model vs station: bias and mean absolute error per city (only days with both values)."""
    both = df.dropna(subset=["om_tmean", "st_tmean"])
    diff = both["om_tmean"] - both["st_tmean"]
    return (both.assign(diff=diff, absdiff=diff.abs())
                .groupby("istat_code")
                .agg(days=("diff", "size"), bias_c=("diff", "mean"), mae_c=("absdiff", "mean"))
                .round(2))
