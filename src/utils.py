"""Small helpers shared by the notebooks."""
import math
import re
import time
import unicodedata

import requests

from src.config import USER_AGENT


def haversine_km(lat1, lon1, lat2, lon2):
    """Great-circle distance between two points in km."""
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def normalize_name(name):
    """Lower case, no accents, no punctuation: 'Bolzano-Bozen' -> 'bolzano bozen'."""
    if name is None:
        return ""
    text = unicodedata.normalize("NFKD", str(name))
    text = "".join(c for c in text if not unicodedata.combining(c))
    text = re.sub(r"\[.*?\]", "", text)          # Wikipedia footnotes
    text = re.sub(r"[^a-zA-Z0-9]+", " ", text)
    return text.strip().lower()


def clean_city_name(name):
    """Remove Wikipedia markers: footnotes [1], daggers (capitals) and stars. 'Trento †' -> 'Trento'."""
    text = re.sub(r"\[.*?\]", "", str(name))
    text = re.sub(r"[†‡*§#]", "", text)
    return re.sub(r"\s+", " ", text).strip()


def name_parts(name):
    """Bilingual names, so each language can be searched on its own:
    'Bolzano-Bozen' -> ['Bolzano-Bozen', 'Bolzano', 'Bozen']

    Only '-' and '/' are split. Wikipedia's 'English (Italian)' form, e.g. 'Padua (Padova)',
    is kept whole; notebook 03 recovers the regional capitals by their Italian name.
    """
    parts = [p.strip() for p in re.split(r"[-/]", name) if p.strip()]
    return [name] + parts if len(parts) > 1 else [name]


def get_json(url, params, retries=6, pause=2.0):
    """GET with a polite User-Agent. Retries with growing pauses on network
    timeouts, dropped connections and temporary server errors."""
    for attempt in range(retries):
        try:
            resp = requests.get(url, params=params, headers={"User-Agent": USER_AGENT},
                                timeout=(10, 60))          # 10 s to connect, 60 s to read
        except (requests.exceptions.Timeout, requests.exceptions.ConnectionError) as err:
            wait = pause * 2 ** attempt
            print(f"  network problem ({type(err).__name__}), retry {attempt + 1}/{retries} in {wait:.0f}s")
            time.sleep(wait)
            continue
        if resp.status_code == 200:
            return resp.json()
        if resp.status_code in (429, 500, 502, 503, 504):
            wait = pause * 2 ** attempt
            print(f"  server busy ({resp.status_code}), retry {attempt + 1}/{retries} in {wait:.0f}s")
            time.sleep(wait)
            continue
        resp.raise_for_status()
    raise RuntimeError(f"Gave up after {retries} tries: {url} {params}")


def season_of(month):
    return {12: "Winter", 1: "Winter", 2: "Winter",
            3: "Spring", 4: "Spring", 5: "Spring",
            6: "Summer", 7: "Summer", 8: "Summer"}.get(month, "Autumn")


def add_source(fig, text="Data: Open-Meteo.com (CC BY 4.0)"):
    """Write the data credit under a chart, as the CC BY licences require."""
    fig.text(0.99, 0.005, text, ha="right", va="bottom", fontsize=7, color="gray")
