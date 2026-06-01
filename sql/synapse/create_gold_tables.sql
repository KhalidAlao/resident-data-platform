CREATE TABLE gold.daily_request_summary (
    request_day DATE,
    service_name VARCHAR(100),
    total_requests INT,
    resolved_requests INT,
    avg_days_to_resolve FLOAT
);
