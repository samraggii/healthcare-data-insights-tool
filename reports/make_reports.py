
import sqlite3
import pandas as pd

DB_PATH = "healthcare.db"

QUERIES = {
    "member_months_by_plan": """
WITH months AS (
  SELECT dm.plan_id,(julianday(enrollment_end) - julianday(enrollment_start)) / 30.4375 AS member_months
  FROM dim_member dm
)
SELECT plan_id, ROUND(SUM(member_months),2) AS member_months
FROM months
GROUP BY plan_id;
""",
    "pmpm_by_plan": """
WITH mm AS (
  SELECT dm.plan_id, (julianday(dm.enrollment_end) - julianday(dm.enrollment_start)) / 30.4375 AS member_months
  FROM dim_member dm
),
paid AS (
  SELECT dm.plan_id, SUM(fc.paid_amount) AS paid
  FROM fact_claim fc JOIN dim_member dm ON fc.member_id=dm.member_id
  GROUP BY dm.plan_id
)
SELECT paid.plan_id, ROUND(paid.paid / NULLIF(SUM(mm.member_months),0), 2) AS pmpm
FROM paid JOIN mm ON paid.plan_id=mm.plan_id
GROUP BY paid.plan_id;
""",
    "claims_per_1000_mm": """
WITH mm AS (
  SELECT dm.plan_id, (julianday(dm.enrollment_end) - julianday(dm.enrollment_start)) / 30.4375 AS member_months
  FROM dim_member dm
),
clm AS (
  SELECT dm.plan_id, COUNT(*) AS claims_ct
  FROM fact_claim fc JOIN dim_member dm ON fc.member_id=dm.member_id
  GROUP BY dm.plan_id
)
SELECT clm.plan_id, ROUND(clm.claims_ct / NULLIF(SUM(mm.member_months),0) * 1000.0, 1) AS claims_per_1000_mm
FROM clm JOIN mm ON clm.plan_id=mm.plan_id
GROUP BY clm.plan_id;
""",
    "ed_visits_per_1000_mm": """
WITH mm AS (
  SELECT dm.plan_id,(julianday(dm.enrollment_end) - julianday(dm.enrollment_start)) / 30.4375 AS member_months
  FROM dim_member dm
),
ed AS (
  SELECT dm.plan_id, COUNT(*) AS ed_visits
  FROM fact_claim fc JOIN dim_member dm ON fc.member_id=dm.member_id
  WHERE fc.place_of_service='23'
  GROUP BY dm.plan_id
)
SELECT ed.plan_id, ROUND(ed.ed_visits / NULLIF(SUM(mm.member_months),0) * 1000.0, 1) AS ed_visits_per_1000_mm
FROM ed JOIN mm ON ed.plan_id=mm.plan_id
GROUP BY ed.plan_id;
""",
    "readmission_30d_proxy": """
WITH ip AS (
  SELECT claim_id, member_id, service_date
  FROM fact_claim
  WHERE place_of_service='21'
),
pairs AS (
  SELECT a.member_id,a.service_date AS index_dt,MIN(b.service_date) AS next_ip_dt
  FROM ip a
  LEFT JOIN ip b
    ON a.member_id=b.member_id AND b.service_date > a.service_date
  GROUP BY a.member_id, a.service_date
)
SELECT COUNT(*) AS index_ip,SUM(CASE WHEN next_ip_dt IS NOT NULL AND julianday(next_ip_dt) - julianday(index_dt) <= 30 THEN 1 ELSE 0 END) AS readmits_30d,
       ROUND(SUM(CASE WHEN next_ip_dt IS NOT NULL AND julianday(next_ip_dt) - julianday(index_dt) <= 30 THEN 1 ELSE 0 END) * 1.0 / NULLIF(COUNT(*),0), 4) AS readmit_rate
FROM pairs;
""",
}

def main():
    conn = sqlite3.connect(DB_PATH)
    writer = pd.ExcelWriter("reports/kpi_report.xlsx", engine="xlsxwriter")
    for name, sql in QUERIES.items():
        df = pd.read_sql_query(sql, conn)
        df.to_excel(writer, sheet_name=name[:31], index=False)
    writer.close()
    conn.close()
    print("Wrote reports/kpi_report.xlsx with KPI tabs.")

if __name__ == "__main__":
    main()
