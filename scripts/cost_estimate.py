# Estimasi biaya rough — bisa dikembangkan
aws = {
    "s3": 500,
    "emr": 2000,
    "redshift": 1500,
}
gcp = {
    "storage": 400,
    "query": 300,
}

print("AWS monthly:", sum(aws.values()))
print("GCP monthly:", sum(gcp.values()))
print("AWS yearly:", sum(aws.values()) * 12)
print("GCP yearly:", sum(gcp.values()) * 12)