CREATE EXTENSION IF NOT EXISTS postgis;

CREATE TABLE neighborhoods (
  neighborhood_id SERIAL PRIMARY KEY,
  name TEXT,
  population INTEGER,
  socioeconomics JSONB,
  geom GEOMETRY(MULTIPOLYGON,4326)
);

CREATE TABLE service_requests (
  id TEXT PRIMARY KEY,
  created_at TIMESTAMP WITH TIME ZONE,
  resolved_at TIMESTAMP WITH TIME ZONE,
  category TEXT,
  lat DOUBLE PRECISION,
  lon DOUBLE PRECISION,
  neighborhood_id INTEGER REFERENCES neighborhoods(neighborhood_id),
  text TEXT,
  status TEXT,
  raw JSONB
);

CREATE TABLE social_posts (
  post_id TEXT PRIMARY KEY,
  created_at TIMESTAMP WITH TIME ZONE,
  text TEXT,
  lat DOUBLE PRECISION,
  lon DOUBLE PRECISION,
  neighborhood_id INTEGER REFERENCES neighborhoods(neighborhood_id),
  sentiment_score DOUBLE PRECISION,
  sentiment_label TEXT,
  sentiment_confidence DOUBLE PRECISION,
  geo_confidence TEXT,
  raw JSONB
);

CREATE TABLE transit_events (
  id SERIAL PRIMARY KEY,
  event_time TIMESTAMP WITH TIME ZONE,
  route_id TEXT,
  vehicle_id TEXT,
  delay_seconds INTEGER,
  stop_id TEXT,
  lat DOUBLE PRECISION,
  lon DOUBLE PRECISION,
  neighborhood_id INTEGER REFERENCES neighborhoods(neighborhood_id),
  raw JSONB
);

-- aggregate table for materialized KPIs
CREATE TABLE neighborhood_aggregates (
  neighborhood_id INTEGER REFERENCES neighborhoods(neighborhood_id),
  date DATE,
  hour INTEGER,
  req_count INTEGER,
  neg_sent_pct DOUBLE PRECISION,
  avg_resolution_hours DOUBLE PRECISION,
  avg_sentiment DOUBLE PRECISION,
  avg_delay_seconds DOUBLE PRECISION,
  need_score DOUBLE PRECISION,
  PRIMARY KEY (neighborhood_id, date, hour)
);
