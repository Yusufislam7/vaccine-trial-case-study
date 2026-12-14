# Case Study Modul 10 — Global Vaccine Trial Analytics

## Cara Menjalankan
1. `python data/generate_trial_data.py` — buat database simulasi
2. `python scripts/analytics_sql.py` — jalankan analitik SQL
3. `python scripts/visualize.py` — hasilkan visualisasi

## Skenario
Perusahaan farmasi melakukan analitik uji vaksin global lintas negara.
Data harus patuh GDPR (EU) dan UU PDP (Indonesia).

## Arsitektur yang Dievaluasi
- **AWS Stack**: S3 (raw storage) → EMR (Spark jobs) → Redshift (analytics)
- **GCP Pembanding**: BigQuery (serverless queries)

## Compliance
- GDPR (EU)
- UU PDP (Indonesia)
- HIPAA-compliant architecture

## Expected Outcomes
Analitik uji coba dipercepat (efikasi, adverse events) sambil memastikan
kepatuhan terhadap hukum privasi internasional.

## Struktur Proyek
- `docs/` — analisis lengkap
- `diagrams/` — diagram arsitektur
- `queries/` — query BigQuery
- `scripts/` — estimasi biaya