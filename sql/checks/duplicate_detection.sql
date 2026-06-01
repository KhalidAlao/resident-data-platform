SELECT request_id, COUNT(*) AS duplicate_count
FROM bronze.resident_requests
GROUP BY request_id
HAVING COUNT(*) > 1;
