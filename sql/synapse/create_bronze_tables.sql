CREATE TABLE bronze.resident_requests (
    request_id INT,
    resident_id INT,
    service_code VARCHAR(20),
    ward_code VARCHAR(20),
    channel VARCHAR(20),
    status VARCHAR(20),
    request_date DATE,
    resolved_date DATE
);
