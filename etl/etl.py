
import pandas as pd
import sqlite3
from datetime import datetime

DB_PATH = "healthcare.db"

def load_csvs():
    members = pd.read_csv("data/members.csv", parse_dates=["dob","enrollment_start","enrollment_end"])
    providers = pd.read_csv("data/providers.csv")
    products = pd.read_csv("data/products.csv")
    claims = pd.read_csv("data/claims.csv", parse_dates=["service_date"])
    return members, providers, products, claims

def transform_members(df):
    df = df.copy()
    df["age"] = (pd.Timestamp("2025-10-01") - df["dob"]).dt.days // 365
    df["coverage_days"] = (df["enrollment_end"] - df["enrollment_start"]).dt.days.clip(lower=0)
    return df

def connect_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def create_schema(conn):
    with open("sql/schema.sql","r") as f:
        conn.executescript(f.read())

def load_to_db(conn, members, providers, products, claims):
    members[["member_id","dob","gender","plan_id","enrollment_start","enrollment_end"]].to_sql("dim_member", conn, if_exists="append", index=False)
    providers.to_sql("dim_provider", conn, if_exists="append", index=False)
    products.to_sql("dim_product", conn, if_exists="append", index=False)
    claims.to_sql("fact_claim", conn, if_exists="append", index=False)

def main():
    members, providers, products, claims = load_csvs()
    members = transform_members(members)
    conn = connect_db()
    create_schema(conn)
    load_to_db(conn, members, providers, products, claims)
    conn.commit()
    conn.close()
    print("ETL complete. SQLite DB created at healthcare.db")

if __name__ == "__main__":
    main()
