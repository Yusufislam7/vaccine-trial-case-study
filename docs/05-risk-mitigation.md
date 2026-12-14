# 5. Risk & Mitigation

| Risk | Dampak | Mitigasi |
|---|---|---|
| Data residency violation | Tinggi | Region-locked S3, kontrol akses |
| Vendor lock-in | Medium | Abstraksi storage API, export format terbuka |
| Biaya membengkak | Medium | Budget alert, lifecycle policy S3 |
| Kegagalan EMR job | Medium | Checkpoint, retry, monitoring |
| Kebocoran data | Tinggi | Enkripsi KMS, audit CloudTrail, least privilege |