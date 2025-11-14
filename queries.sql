-- Sample SQL queries for analyzing web logs

-- 1. Count total requests
SELECT COUNT(*) as total_requests FROM parsed_logs;

-- 2. Requests by status code
SELECT 
    status_code,
    COUNT(*) as count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) as percentage
FROM parsed_logs
GROUP BY status_code
ORDER BY count DESC;

-- 3. Top 10 most requested paths
SELECT 
    path,
    COUNT(*) as request_count
FROM parsed_logs
GROUP BY path
ORDER BY request_count DESC
LIMIT 10;

-- 4. Top 10 IP addresses by request count
SELECT 
    ip_address,
    COUNT(*) as request_count
FROM parsed_logs
GROUP BY ip_address
ORDER BY request_count DESC
LIMIT 10;

-- 5. Requests by HTTP method
SELECT 
    method,
    COUNT(*) as count
FROM parsed_logs
GROUP BY method
ORDER BY count DESC;

-- 6. Average response size by status code
SELECT 
    status_code,
    COUNT(*) as request_count,
    ROUND(AVG(response_size), 2) as avg_response_size,
    MAX(response_size) as max_response_size
FROM parsed_logs
WHERE response_size IS NOT NULL
GROUP BY status_code
ORDER BY status_code;

-- 7. Requests per hour
SELECT 
    DATE_TRUNC('hour', timestamp) as hour,
    COUNT(*) as request_count
FROM parsed_logs
WHERE timestamp IS NOT NULL
GROUP BY hour
ORDER BY hour;

-- 8. 404 errors
SELECT 
    path,
    COUNT(*) as error_count
FROM parsed_logs
WHERE status_code = 404
GROUP BY path
ORDER BY error_count DESC
LIMIT 10;

-- 9. Most common user agents
SELECT 
    user_agent,
    COUNT(*) as count
FROM parsed_logs
GROUP BY user_agent
ORDER BY count DESC
LIMIT 10;

-- 10. Traffic by day of week
SELECT 
    TO_CHAR(timestamp, 'Day') as day_of_week,
    COUNT(*) as request_count
FROM parsed_logs
WHERE timestamp IS NOT NULL
GROUP BY day_of_week, EXTRACT(DOW FROM timestamp)
ORDER BY EXTRACT(DOW FROM timestamp);
