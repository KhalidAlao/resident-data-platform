CREATE VIEW gold.vw_daily_request_summary AS
SELECT request_day, service_name, total_requests, resolved_requests, avg_days_to_resolve
FROM gold.daily_request_summary;
