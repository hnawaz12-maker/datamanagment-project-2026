# Weather Analysis of Italian Cities

Data Management · Università degli Studi di Milano-Bicocca · 2026–2027 · Prof. Andrea Maurino

How do temperature and rainfall vary across 93 Italian cities (2016–2025), what explains the
differences, and how reliable is free modelled weather data compared with real weather stations?

## Team and roles

| Member | Matricola | Main responsibility | Notebooks |
|---|---|---|---|
| Rabsha Shakeel | 953778 | City data: Wikipedia, ISTAT, geocoding, city selection · Q1, Q4 · operational guide and final delivery | 01, 02, 03, 09 |
| Hamza Nawaz | 952998 | Environment and pipeline: Docker, Open-Meteo, integration, MySQL star schema · Q5, parameterised query | 04, 07, 11 |
| Samra Almas | 953059 | Station data and quality: Meteostat, profiling, completeness, consistency, accuracy · Q2, Q3 · GenAI log | 05, 06, 08, 10 |

Everyone reviews the others' notebooks before they are merged, and all three write the report and slides.

**How we work:** each member works on a branch for their own notebooks, commits from their own
GitHub account, and opens a pull request that another member reviews.

## Pipeline

```
Wikipedia ─┐
ISTAT ─────┤                                            ┌─ 06 profiling
Open-Meteo ┼─► MongoDB (raw zone) ─► 07 integrate + clean ─► MySQL star schema ─┼─ 08 data quality
Meteostat ─┘   01–05                                    └─ 09–11 SQL + charts (Q1–Q5)
```

## Repository layout

```
docker-compose.yml   MongoDB 8, MySQL 8, Jupyter
src/                 shared code: settings, DB connections, quality rules, SQL loader
notebooks/           01–11, run in order
sql/schema.sql       star schema (cities, dates, weather_daily)
sql/queries.sql      one named query per research question
data/raw/            downloads (not in git, shared via Drive)
data/processed/      selected cities, profiling and quality tables
charts/              figures used in the report and slides
docs/                operational guide, GenAI log, decisions log, data sources and licences
```

## Quick start

```bash
cp .env.example .env        # then set passwords and your e-mail in USER_AGENT
docker compose up -d --build
# open http://localhost:8889 and run notebooks/01 … 11 in order
```

Full instructions: [docs/operational_guide.md](docs/operational_guide.md).

## Data sources and licences

| Source | Access | Licence / terms |
|---|---|---|
| Wikipedia, *List of cities in Italy* | Scraped once, identified User-Agent | CC BY-SA 4.0 |
| Open-Meteo Geocoding and Historical Weather API | REST API | Data CC BY 4.0; free API for non-commercial use, < 10,000 calls/day (credit Open-Meteo) |
| Meteostat | Python library | CC BY 4.0 per current docs (library 1.x README says CC BY-NC 4.0); credit Meteostat and its data providers |
| ISTAT SITUAS, *Comuni - Caratteristiche del territorio* | Excel export | CC BY 4.0 (istat.it legal notes) |

Full citations, ready for the report: [docs/data_sources_and_licences.md](docs/data_sources_and_licences.md).
Every chart carries a small data credit, and `data/SOURCES.md` travels with the shared data folder.
