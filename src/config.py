"""Project-wide settings. Every notebook imports from here so the numbers stay the same everywhere."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_RAW = ROOT / "data" / "raw"
DATA_PROCESSED = ROOT / "data" / "processed"
CHARTS = ROOT / "charts"

# Study period: the last ten complete years
START_DATE = "2016-01-01"
END_DATE = "2025-12-31"
EXPECTED_DAYS = 3653

# City selection rule (proposal, section 2)
MIN_DISTANCE_KM = 25

# Station matching rule (proposal, section 5)
STATION_MAX_KM = 50
STATION_MIN_COVERAGE = 0.5

# Hot day threshold for Q3
HOT_DAY_C = 35.0

# Thresholds used to classify a city for Q5
MOUNTAIN_ALTITUDE_M = 600

USER_AGENT = os.getenv(
    "USER_AGENT",
    "BicoccaDataManagementProject/1.0 (student project)",
)

WIKIPEDIA_URL = "https://en.wikipedia.org/wiki/List_of_cities_in_Italy"
GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
ARCHIVE_URL = "https://archive-api.open-meteo.com/v1/archive"

# Regional capitals by Italian name, keyed by region (first word of the Italian region name).
# Notebook 03 finds each one in the ISTAT file, so they are identified by official code.
REGION_CAPITALS_IT = {
    "abruzzo": "L'Aquila", "valle": "Aosta", "puglia": "Bari", "basilicata": "Potenza",
    "calabria": "Catanzaro", "campania": "Napoli", "emilia": "Bologna", "friuli": "Trieste",
    "lazio": "Roma", "liguria": "Genova", "lombardia": "Milano", "marche": "Ancona",
    "molise": "Campobasso", "piemonte": "Torino", "sardegna": "Cagliari", "sicilia": "Palermo",
    "trentino": "Trento", "toscana": "Firenze", "umbria": "Perugia", "veneto": "Venezia",
}

# First word of the English region name -> first word of the Italian one
# (Open-Meteo is called with language=it, ISTAT is in Italian).
REGION_EN_TO_IT = {
    "abruzzo": "abruzzo", "aosta": "valle", "apulia": "puglia",
    "basilicata": "basilicata", "calabria": "calabria", "campania": "campania",
    "emilia": "emilia", "friuli": "friuli", "lazio": "lazio", "liguria": "liguria",
    "lombardy": "lombardia", "marche": "marche", "molise": "molise",
    "piedmont": "piemonte", "sardinia": "sardegna", "sicily": "sicilia",
    "trentino": "trentino", "tuscany": "toscana", "umbria": "umbria",
    "veneto": "veneto",
}
