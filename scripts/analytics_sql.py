import sqlite3
import pandas as pd

conn = sqlite3.connect('data/vaccine_trial.db')

# 1. Efficacy per negara
q1 = """
SELECT country,
       COUNT(*) AS total_patients,
       ROUND(AVG(efficacy_score), 2) AS avg_efficacy
FROM trial_results
GROUP BY country
ORDER BY avg_efficacy DESC;
"""
print("=== Efficacy per Negara ===")
print(pd.read_sql(q1, conn))

# 2. Adverse events Vaccine vs Placebo
q2 = """
SELECT vaccine_group, adverse_event, COUNT(*) AS jumlah
FROM trial_results
WHERE adverse_event != 'none'
GROUP BY vaccine_group, adverse_event
ORDER BY vaccine_group, jumlah DESC;
"""
print("\n=== Adverse Events ===")
print(pd.read_sql(q2, conn))

conn.close()