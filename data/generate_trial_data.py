import pandas as pd
import numpy as np
import sqlite3

np.random.seed(42)
n = 5000

countries = ['Indonesia', 'Germany', 'France', 'Japan', 'USA']
events = ['headache', 'fever', 'fatigue', 'nausea', 'none']

df = pd.DataFrame({
    'patient_id': range(1, n+1),
    'country': np.random.choice(countries, n),
    'age': np.random.randint(18, 80, n),
    'vaccine_group': np.random.choice(['Vaccine', 'Placebo'], n),
    'adverse_event': np.random.choice(events, n, p=[0.15, 0.1, 0.1, 0.05, 0.6]),
    'efficacy_score': np.random.normal(85, 10, n).round(2)
})

df.to_csv('data/vaccine_trial.csv', index=False)

# Simpan ke SQLite biar ada "database"
conn = sqlite3.connect('data/vaccine_trial.db')
df.to_sql('trial_results', conn, if_exists='replace', index=False)
conn.close()
print("Database dibuat: data/vaccine_trial.db (tabel: trial_results)")