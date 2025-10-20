
import sqlite3
import pandas as pd

DB_PATH = "healthcare.db"

CHECKS = [
    ("member_id_uniqueness", "SELECT COUNT(*) AS total, COUNT(DISTINCT member_id) AS distinct_ct FROM dim_member"),
    ("provider_id_uniqueness", "SELECT COUNT(*) AS total, COUNT(DISTINCT provider_id) AS distinct_ct FROM dim_provider"),
    ("claim_fk_integrity", "SELECT COUNT(*) AS broken_fk FROM fact_claim fc LEFT JOIN dim_member dm ON fc.member_id=dm.member_id WHERE dm.member_id IS NULL"),
    ("paid_le_allowed", "SELECT COUNT(*) AS violations FROM fact_claim WHERE paid_amount > allowed_amount"),
    ("nulls_in_required", "SELECT SUM(CASE WHEN member_id IS NULL THEN 1 ELSE 0 END) AS null_member, SUM(CASE WHEN provider_id IS NULL THEN 1 ELSE 0 END) AS null_provider FROM fact_claim"),
    ("date_in_enrollment", "SELECT COUNT(*) AS out_of_range FROM fact_claim fc JOIN dim_member dm ON fc.member_id=dm.member_id WHERE fc.service_date < dm.enrollment_start OR fc.service_date > dm.enrollment_end")
]

def run_checks():
    conn = sqlite3.connect(DB_PATH)
    results = []
    for name, sql in CHECKS:
        df = pd.read_sql_query(sql, conn)
        df.insert(0, "check_name", name)
        results.append(df)
    conn.close()
    out = pd.concat(results, ignore_index=True)
    out.to_csv("validation/validation_report.csv", index=False)
    print("Validation report written to validation/validation_report.csv")

if __name__ == "__main__":
    run_checks()
