-- Initialize database schema for web logs

CREATE TABLE IF NOT EXISTS raw_logs (
    id SERIAL PRIMARY KEY,
    log_line TEXT NOT NULL,
    ingested_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS parsed_logs (
    id SERIAL PRIMARY KEY,
    ip_address VARCHAR(45),
    timestamp TIMESTAMP,
    method VARCHAR(10),
    path TEXT,
    status_code INTEGER,
    response_size INTEGER,
    user_agent TEXT,
    referer TEXT,
    processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_parsed_logs_timestamp ON parsed_logs(timestamp);
CREATE INDEX idx_parsed_logs_status ON parsed_logs(status_code);
CREATE INDEX idx_parsed_logs_ip ON parsed_logs(ip_address);
