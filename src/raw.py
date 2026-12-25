"""Turn the raw MongoDB documents into flat pandas tables."""
import pandas as pd


def openmeteo_frame(db):
    parts = []
    for d in db["openmeteo_daily"].find({}, {"istat_code": 1, "response.daily": 1}):
        df = pd.DataFrame(d["response"]["daily"])
        df["istat_code"] = d["istat_code"]
        parts.append(df)
    df = pd.concat(parts, ignore_index=True).rename(columns={
        "time": "date",
        "temperature_2m_max": "om_tmax", "temperature_2m_min": "om_tmin",
        "temperature_2m_mean": "om_tmean", "precipitation_sum": "om_precip",
    })
    df["date"] = pd.to_datetime(df["date"])
    return df


def meteostat_frame(db):
    parts = []
    for d in db["meteostat_daily"].find({"station_id": {"$ne": None}},
                                        {"istat_code": 1, "station_id": 1, "daily": 1}):
        df = pd.DataFrame(d["daily"])
        df["istat_code"] = d["istat_code"]
        df["station_id"] = d["station_id"]
        parts.append(df)
    df = pd.concat(parts, ignore_index=True).rename(columns={
        "time": "date", "tmax": "st_tmax", "tmin": "st_tmin",
        "tavg": "st_tmean", "prcp": "st_precip",
    })
    df["date"] = pd.to_datetime(df["date"])
    return df[["istat_code", "station_id", "date", "st_tmax", "st_tmin", "st_tmean", "st_precip"]]


def stations_frame(db):
    return pd.DataFrame(list(db["meteostat_daily"].find({}, {"_id": 0, "daily": 0})))


def profile(df, name):
    """Rows, missing values, min and max per column: the 'before cleaning' numbers."""
    out = pd.DataFrame({
        "source": name,
        "rows": len(df),
        "missing": df.isna().sum(),
        "missing_pct": (df.isna().mean() * 100).round(2),
        "min": df.min(numeric_only=False),
        "max": df.max(numeric_only=False),
    })
    return out.reset_index(names="column")
