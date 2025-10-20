# 🏥 Healthcare Data Insights Tool

A complete **ETL + Validation + KPI Reporting pipeline** for healthcare data built using **Python**, **SQLite**, and **SQL**.  
This project simulates real-world analytics processes used in **care management program evaluation**, **payer analytics**, and **value demonstration** for healthcare organizations.

---

## 🚀 Project Overview

**Objective:**  
To demonstrate the design and implementation of an end-to-end analytics workflow — from raw healthcare data ingestion to validated reporting and KPI generation.

**Key Capabilities:**
- Extract, Transform, and Load (ETL) mock **member**, **provider**, and **claims** data.
- Apply **data validation** checks to ensure data integrity and consistency.
- Generate **key healthcare performance metrics** (PMPM, utilization, ED visit rate, readmission proxy).
- Produce an **Excel KPI Report** consumable by analysts and business stakeholders.
- Follow a **documented, auditable methodology** for reproducible analytics.

---

## 🧠 Skills Demonstrated

| Category | Tools / Concepts |
|-----------|------------------|
| **Data Engineering** | Python (pandas, sqlite3), ETL workflows |
| **Database Design** | Dimensional modeling (members, providers, products, claims) |
| **Data Validation** | Referential integrity, range checks, business rule enforcement |
| **Analytics / Metrics** | PMPM, Utilization per 1000, ED Visit Rate, 30-Day Readmit Proxy |
| **Reporting** | Excel (xlsxwriter), KPI dashboards |
| **Documentation** | Readable SQL, methodology notes, version control (Git/GitHub) |

---

## 📂 Folder Structure
healthcare_insights_tool/
│
├── data/              # Mock CSVs: members, claims, providers, products
├── etl/               # ETL script (Python)
├── validation/        # Validation script & output CSV
├── reports/           # KPI report generator
├── sql/               # SQL schema & KPI definitions
├── README.md          # Documentation (this file)
└── healthcare.db      # Created after ETL (SQLite database)

---

## ⚙️ How to Run

### 1️⃣ Install dependencies

   pip install pandas xlsxwriter

### 2️⃣ Run the ETL pipeline
   python etl/etl.py
Creates healthcare.db and loads all mock data tables.

### 3️⃣ Validate data quality
   python validation/validate.py
Generates a report: validation/validation_report.csv

### 4️⃣ Generate KPI reports
   python reports/make_reports.py
Outputs an Excel file: reports/kpi_report.xlsx
This file includes multiple KPI tabs for analysis and review.


## 📊 Key Metrics Defined

| KPI                          | Definition                                                 | Purpose                                 |
| ---------------------------- | ---------------------------------------------------------- | --------------------------------------- |
| **PMPM**                     | Paid per Member per Month                                  | Measure cost efficiency                 |
| **Utilization per 1000**     | Claims / Member Months × 1000                              | Monitor service use rate                |
| **ED Visit Rate**            | ED (POS=23) Claims / Member Months × 1000                  | Track emergency care dependency         |
| **30-Day Readmission Proxy** | % of inpatient claims (POS=21) with next IP within 30 days | Evaluate continuity and quality of care |

### Sample Screenshot



### Author 
Samraggi Singh
samraggisingh@gmail.com
