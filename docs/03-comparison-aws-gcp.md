# 3. Perbandingan AWS Stack vs GCP BigQuery

| Aspek | AWS (S3+EMR+Redshift) | GCP (BigQuery) |
|---|---|---|
| Storage | S3 (object, lifecycle) | Cloud Storage / BigQuery managed |
| Processing | EMR (managed Spark) | BigQuery serverless |
| Analytics | Redshift (warehouse) | BigQuery (serverless) |
| Ops overhead | Medium (cluster sizing) | Low (serverless) |
| Cost model | Cluster hours + storage | Per-query + storage |
| Compliance | HIPAA-eligible, region EU/Asia | HIPAA-eligible, region EU/Asia |
| Lock-in | Medium (S3 API) | Medium (BigQuery SQL) |

## Kesimpulan
- **AWS** unggul untuk pipeline batch berat & kontrol penuh
- **GCP BigQuery** unggul untuk query ad-hoc tanpa manajemen cluster
- Rekomendasi: AWS sebagai backbone, BigQuery untuk eksplorasi