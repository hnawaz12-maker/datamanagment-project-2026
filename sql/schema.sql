-- Clean zone: star schema (owner: Hamza Nawaz)
-- Loaded automatically by the MySQL container on first start, and re-created by notebook 07
-- on every load, so a change here never needs a database reset.

CREATE TABLE IF NOT EXISTS cities (
    city_id              CHAR(6)       NOT NULL PRIMARY KEY,   -- ISTAT code
    name                 VARCHAR(80)   NOT NULL,                -- official ISTAT name
    name_en              VARCHAR(80),                             -- Wikipedia (English) name
    region               VARCHAR(60)   NOT NULL,
    population           INT,
    latitude             DECIMAL(8,5)  NOT NULL,
    longitude            DECIMAL(8,5)  NOT NULL,
    altitude_m           INT,
    is_coastal           TINYINT(1),
    is_capital           TINYINT(1),
    zone                 ENUM('mountain','coastal','inland'),
    grid_distance_km     DECIMAL(6,2),
    station_id           VARCHAR(10),
    station_name         VARCHAR(100),
    station_distance_km  DECIMAL(6,2),
    station_elev_diff_m  INT
);

CREATE TABLE IF NOT EXISTS dates (
    date_id  DATE        NOT NULL PRIMARY KEY,
    year     SMALLINT    NOT NULL,
    month    TINYINT     NOT NULL,
    season   VARCHAR(6)  NOT NULL
);

CREATE TABLE IF NOT EXISTS weather_daily (
    city_id       CHAR(6)       NOT NULL,
    date_id       DATE          NOT NULL,
    om_tmax       DECIMAL(5,2),
    om_tmin       DECIMAL(5,2),
    om_tmean      DECIMAL(5,2),
    om_precip     DECIMAL(6,2),
    st_tmax       DECIMAL(5,2),
    st_tmin       DECIMAL(5,2),
    st_tmean      DECIMAL(5,2),
    st_precip     DECIMAL(6,2),
    quality_flag  VARCHAR(30)   NOT NULL DEFAULT 'ok',
    PRIMARY KEY (city_id, date_id),
    INDEX idx_date (date_id),
    CONSTRAINT fk_city FOREIGN KEY (city_id) REFERENCES cities(city_id),
    CONSTRAINT fk_date FOREIGN KEY (date_id) REFERENCES dates(date_id)
);
