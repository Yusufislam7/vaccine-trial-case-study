# 1. Konteks & Constraint

## Konteks Bisnis
- Perusahaan farmasi multinasional
- Uji vaksin fase III di ≥10 negara (EU, Asia, Amerika)
- Data: eCRF, lab, adverse events, vital signs
- Keputusan: lanjut/tidak lanjut fase berikutnya

## Data Landscape (5V)
| V | Deskripsi |
|---|---|
| Volume | ~20 TB/tahun |
| Velocity | Batch harian + streaming adverse events |
| Variety | Terstruktur (eCRF), semi (FHIR), teks bebas |
| Veracity | Missing 10–15%, format antar-negara berbeda |
| Value | Deteksi sinyal adverse event lebih cepat |

## Constraint
| Constraint | Detail |
|---|---|
| GDPR | Data subjek EU tidak keluar EU tanpa safeguard |
| UU PDP | Data subjek Indonesia diproses di dalam RI |
| HIPAA | Enkripsi at-rest/in-transit, audit log, BAA |
| Latency | Analitik adverse event < 24 jam |
| Budget | OPEX terkendali, tanpa CAPEX besar |
| Tim | Kecil, butuh managed services |