import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect('data/vaccine_trial.db')

# Efek samping per grup
df = pd.read_sql("""
SELECT vaccine_group, adverse_event, COUNT(*) as jumlah
FROM trial_results
WHERE adverse_event != 'none'
GROUP BY vaccine_group, adverse_event
""", conn)

pivot = df.pivot(index='adverse_event', columns='vaccine_group', values='jumlah')
pivot.plot(kind='bar', figsize=(8,5))
plt.title('Adverse Events: Vaccine vs Placebo')
plt.ylabel('Jumlah Pasien')
plt.tight_layout()
plt.savefig('docs/visual_adverse_events.png')
plt.show()