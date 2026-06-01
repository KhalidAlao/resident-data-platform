CREATE TABLE silver.resident_requests_clean (
    request_id INT,
    resident_id INT,
    service_code VARCHAR(20),
    service_name VARCHAR(100),
    ward_code VARCHAR(20),
    ward_name VARCHAR(100),
    channel VARCHAR(20),
    status VARCHAR(20),
    request_date DATE,
    resolved_date DATE,
    days_to_resolve INT
);
