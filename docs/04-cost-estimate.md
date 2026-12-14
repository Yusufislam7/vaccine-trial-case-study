# 4. Estimasi Biaya (Rough TCO, 1 tahun)

## Asumsi
- 20 TB/tahun raw data
- EMR: 10 node × 8 jam/hari × 250 hari
- Redshift: 2 node
- BigQuery: 5 TB query/bulan

## AWS
| Komponen | Estimasi |
|---|---|
| S3 (20 TB) | ~$500/bulan |
| EMR | ~$2.000/bulan |
| Redshift | ~$1.500/bulan |
| **Total AWS** | **~$4.000/bulan** |

## GCP BigQuery
| Komponen | Estimasi |
|---|---|
| Storage 20 TB | ~$400/bulan |
| Query 5 TB/bulan | ~$300/bulan |
| **Total GCP** | **~$700/bulan** |

> Angka indikatif — verifikasi dengan pricing calculator resmi.

## Observasi Lab BigQuery
- Query top 10 names California: [isi setelah run di BigQuery]
- Bytes processed: [isi]
- Elapsed time: [isi]
- Cost: $0 (free tier 1 TB/bulan)
- Bucket region: asia-southeast2 (Jakarta) — compliance UU PDP
  ## Observasi Lab BigQuery

- Query: Top 10 names di California (1910–2013)
- Bytes processed: 121.13 MB
- Bytes billed: 10 MB (minimum)
- Elapsed time: 0.7 sec
- Cost: $0 (dalam free tier 1 TB/bulan)
- Output: disimpan di gs://vaccine-trial-case-study-data/results/ca_names.csv
- Bucket region: asia-southeast2 (Jakarta) — compliance UU PDP