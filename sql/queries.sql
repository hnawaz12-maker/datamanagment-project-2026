-- Analysis queries, one block per research question.
-- Notebooks load each block by its "-- name:" line (src/sql.py).

-- name: q1_regions
-- Q1 Where (Rabsha): hottest, coldest, wettest, driest regions, ordered North -> South.
-- Yearly rain = total rain / number of cities / 10 years.
SELECT c.region,
       ROUND(AVG(w.om_tmean), 2)                                    AS mean_temp_c,
       ROUND(SUM(w.om_precip) / COUNT(DISTINCT c.city_id) / 10, 0)  AS yearly_rain_mm,
       ROUND(AVG(c.latitude), 2)                                    AS mean_latitude,
       COUNT(DISTINCT c.city_id)                                    AS cities
FROM weather_daily w
JOIN cities c ON c.city_id = w.city_id
GROUP BY c.region
ORDER BY mean_latitude DESC;

-- name: q2_monthly
-- Q2 Seasons (Samra): monthly mean temperature for every city (the notebook picks a few to plot).
SELECT c.name, c.region, d.month, ROUND(AVG(w.om_tmean), 2) AS mean_temp_c
FROM weather_daily w
JOIN cities c ON c.city_id = w.city_id
JOIN dates  d ON d.date_id = w.date_id
GROUP BY c.city_id, c.name, c.region, d.month
ORDER BY c.name, d.month;

-- name: q2_gap
-- Q2 Seasons (Samra): summer minus winter mean temperature, per city.
SELECT c.name, c.region, c.zone,
       ROUND(AVG(CASE WHEN d.season = 'Summer' THEN w.om_tmean END)
           - AVG(CASE WHEN d.season = 'Winter' THEN w.om_tmean END), 2) AS summer_winter_gap_c
FROM weather_daily w
JOIN cities c ON c.city_id = w.city_id
JOIN dates  d ON d.date_id = w.date_id
GROUP BY c.city_id, c.name, c.region, c.zone
ORDER BY summer_winter_gap_c DESC;

-- name: q3_years
-- Q3 Years (Samra): yearly mean temperature and hot days (max > 35 °C) per city.
SELECT d.year,
       ROUND(AVG(w.om_tmean), 2)                                        AS mean_temp_c,
       ROUND(SUM(w.om_tmax > 35) / COUNT(DISTINCT w.city_id), 2)        AS hot_days_per_city
FROM weather_daily w
JOIN dates d ON d.date_id = w.date_id
GROUP BY d.year
ORDER BY d.year;

-- name: q4_city_profile
-- Q4 Why (Rabsha): one row per city with its characteristics and mean temperature.
SELECT c.name, c.region, c.altitude_m, c.latitude, c.population, c.is_coastal,
       ROUND(AVG(w.om_tmean), 2) AS mean_temp_c
FROM weather_daily w
JOIN cities c ON c.city_id = w.city_id
GROUP BY c.city_id, c.name, c.region, c.altitude_m, c.latitude, c.population, c.is_coastal;

-- name: q5_accuracy
-- Q5 Trust (Hamza): model minus station, only on days the quality flag accepts.
SELECT c.name, c.zone, c.station_distance_km, c.station_elev_diff_m,
       COUNT(w.st_tmean)                                AS days_compared,
       ROUND(AVG(w.om_tmean - w.st_tmean), 2)           AS bias_c,
       ROUND(AVG(ABS(w.om_tmean - w.st_tmean)), 2)      AS mae_c
FROM weather_daily w
JOIN cities c ON c.city_id = w.city_id
WHERE w.quality_flag = 'ok'
GROUP BY c.city_id, c.name, c.zone, c.station_distance_km, c.station_elev_diff_m;

-- name: city_month_history
-- Parameterised query (Hamza): every past daily mean temperature of one city in one month.
-- :city and :month are bound by the driver, never pasted into the string (no SQL injection).
SELECT d.year, w.date_id, w.om_tmean
FROM weather_daily w
JOIN cities c ON c.city_id = w.city_id
JOIN dates  d ON d.date_id = w.date_id
WHERE c.name = :city AND d.month = :month
ORDER BY w.date_id;
