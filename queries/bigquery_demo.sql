-- Demo: analitik adverse events lintas negara
SELECT
  country,
  event_type,
  COUNT(*) AS total_events
FROM `your-project.trial.adverse_events`
WHERE trial_phase = 'III'
GROUP BY country, event_type
ORDER BY total_events DESC
LIMIT 20;

-- Query yang sudah berhasil di lab Modul 10:
SELECT name, gender, number
FROM `bigquery-public-data.usa_names.usa_1910_2013`
WHERE state = 'CA'
ORDER BY number DESC
LIMIT 10;