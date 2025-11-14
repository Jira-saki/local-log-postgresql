#!/usr/bin/env python3
"""
Parse raw Apache logs and insert into structured table
"""
import os
import re
import psycopg2
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

# Apache Combined Log Format regex
LOG_PATTERN = re.compile(
    r'(?P<ip>[\d\.]+) '
    r'- - '
    r'\[(?P<timestamp>[^\]]+)\] '
    r'"(?P<method>\w+) (?P<path>[^\s]+) [^"]*" '
    r'(?P<status>\d+) '
    r'(?P<size>\d+|-) '
    r'"(?P<referer>[^"]*)" '
    r'"(?P<user_agent>[^"]*)"'
)

def get_db_connection():
    """Create database connection"""
    return psycopg2.connect(
        host=os.getenv('DB_HOST', 'localhost'),
        port=os.getenv('DB_PORT', '5432'),
        database=os.getenv('DB_NAME', 'logs_db'),
        user=os.getenv('DB_USER', 'dataeng'),
        password=os.getenv('DB_PASSWORD', 'dataeng123')
    )

def parse_timestamp(timestamp_str):
    """Parse Apache log timestamp"""
    try:
        return datetime.strptime(timestamp_str, '%d/%b/%Y:%H:%M:%S %z')
    except:
        return None

def parse_log_line(log_line):
    """Parse a single log line"""
    match = LOG_PATTERN.match(log_line)
    if not match:
        return None
    
    data = match.groupdict()
    
    return {
        'ip_address': data['ip'],
        'timestamp': parse_timestamp(data['timestamp']),
        'method': data['method'],
        'path': data['path'],
        'status_code': int(data['status']),
        'response_size': int(data['size']) if data['size'] != '-' else None,
        'referer': data['referer'] if data['referer'] != '-' else None,
        'user_agent': data['user_agent']
    }

def process_logs(conn):
    """Parse raw logs and insert into parsed_logs table"""
    cursor = conn.cursor()
    
    # Fetch raw logs
    cursor.execute("SELECT id, log_line FROM raw_logs")
    raw_logs = cursor.fetchall()
    
    print(f"Processing {len(raw_logs)} log entries...")
    
    parsed_count = 0
    failed_count = 0
    
    for log_id, log_line in raw_logs:
        parsed = parse_log_line(log_line)
        
        if parsed:
            cursor.execute("""
                INSERT INTO parsed_logs 
                (ip_address, timestamp, method, path, status_code, response_size, referer, user_agent)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                parsed['ip_address'],
                parsed['timestamp'],
                parsed['method'],
                parsed['path'],
                parsed['status_code'],
                parsed['response_size'],
                parsed['referer'],
                parsed['user_agent']
            ))
            parsed_count += 1
        else:
            failed_count += 1
    
    conn.commit()
    cursor.close()
    
    print(f"Parsed: {parsed_count}, Failed: {failed_count}")

def main():
    try:
        conn = get_db_connection()
        process_logs(conn)
        conn.close()
        print("Done!")
    except Exception as e:
        print(f"Error: {e}")
        raise

if __name__ == "__main__":
    main()
