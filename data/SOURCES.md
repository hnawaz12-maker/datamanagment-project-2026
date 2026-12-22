# Where this data comes from

This folder holds data downloaded for a non-commercial university project
(Data Management, Università degli Studi di Milano-Bicocca, 2026–2027).

| Folder / collection | Source | Licence |
|---|---|---|
| `raw/wikipedia_list_of_cities_in_italy.html`, MongoDB `wikipedia_cities` | Wikipedia contributors, *List of cities in Italy* | CC BY-SA 4.0 |
| `raw/istat/`, MongoDB `istat_comuni` | Istat, SITUAS report *Comuni - Caratteristiche del territorio* (14/12/2026) | CC BY 4.0 |
| MongoDB `geocoding` | Open-Meteo Geocoding API (open-meteo.com) | CC BY 4.0 |
| MongoDB `openmeteo_daily` | Open-Meteo Historical Weather API (open-meteo.com) | CC BY 4.0 |
| MongoDB `meteostat_daily` | Meteostat (meteostat.net) and its data providers | CC BY 4.0 (CC BY-NC 4.0 per library 1.x) |
| `processed/` | Our own work, derived from the sources above | Same terms as the sources |

The processed files were cleaned, joined and aggregated by the project team.
Full citations: `docs/data_sources_and_licences.md`.
