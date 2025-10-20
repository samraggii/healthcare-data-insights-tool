
-- schema.sql: SQLite DDL for healthcare data mart
PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS dim_member;
DROP TABLE IF EXISTS dim_provider;
DROP TABLE IF EXISTS dim_product;
DROP TABLE IF EXISTS fact_claim;

CREATE TABLE dim_member (
  member_id TEXT PRIMARY KEY,
  dob DATE,
  gender TEXT CHECK(gender IN ('F','M','U')),
  plan_id TEXT,
  enrollment_start DATE,
  enrollment_end DATE
);

CREATE TABLE dim_provider (
  provider_id TEXT PRIMARY KEY,
  specialty TEXT,
  in_network INTEGER CHECK(in_network IN (0,1))
);

CREATE TABLE dim_product (
  plan_id TEXT PRIMARY KEY,
  product_name TEXT
);

CREATE TABLE fact_claim (
  claim_id TEXT PRIMARY KEY,
  member_id TEXT REFERENCES dim_member(member_id),
  provider_id TEXT REFERENCES dim_provider(provider_id),
  service_date DATE,
  diagnosis_code TEXT,
  procedure_code TEXT,
  paid_amount REAL,
  allowed_amount REAL,
  place_of_service TEXT,
  claim_type TEXT
);
