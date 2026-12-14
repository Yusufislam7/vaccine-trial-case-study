# 2. Arsitektur

## Diagram
Lihat `diagrams/architecture.mmd`.

## Penjelasan Alur
1. **Ingest**: data dari situs uji → S3 raw (region sesuai residency)
2. **Process**: EMR menjalankan Spark job (cleaning, agregasi)
3. **Analytics**: Redshift untuk query analitik
4. **Pembanding**: BigQuery serverless untuk query ad-hoc
5. **Output**: dashboard efikasi & adverse events

## Keputusan Kunci
- S3 sebagai raw data lake (object storage, durable)
- EMR untuk Spark batch (skalabel, managed)
- Redshift untuk warehouse (analitik terstruktur)
- BigQuery sebagai pembanding serverless