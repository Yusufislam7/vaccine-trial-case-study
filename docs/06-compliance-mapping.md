# 6. Compliance Mapping

| Regulasi | Requirement | Implementasi |
|---|---|---|
| GDPR (EU) | Data residency EU | S3 region eu-*, akses terbatas |
| UU PDP (ID) | Data subjek RI di RI | Region Jakarta, kontrol akses |
| HIPAA (AS) | Enkripsi, audit, BAA | S3 SSE-KMS, CloudTrail, BAA |
| Semua | Least privilege | IAM role, MFA, audit log |