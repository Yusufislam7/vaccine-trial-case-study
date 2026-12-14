# Case Study Modul 10 — Global Vaccine Trial Analytics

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