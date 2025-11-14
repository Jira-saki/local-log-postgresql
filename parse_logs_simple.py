#!/usr/bin/env python3
"""
Parse Apache logs using simple string operations (no regex!)
"""
import os
import psycopg2
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

def get_db_connection():
    """Create database connection"""
    return psycopg2.connect(
        host=os.getenv('DB_HOST', 'localhost'),
        port=os.getenv('DB_PORT', '5432'),
        database=os.getenv('DB_NAME', 'logs_db'),
        user=os.getenv('DB_USER', 'dataeng'),
        password=os.getenv('DB_PASSWORD', 'dataeng123')
    )

def parse_log_line_simple(log_line):
    """Parse log using string operations - easier to understand!"""
    try:
        # Split by space
        parts = log_line.split(' ')
        
        # Extract IP (first part)
        ip_address = parts[0]
        
        # Extract timestamp (between [ and ])
        timestamp_start = log_line.find('[') + 1
        timestamp_end = log_line.find(']')
        timestamp_str = log_line[timestamp_start:timestamp_end]
        
        # Extract request (between first " and second ")
        first_quote = log_line.find('"')
        second_quote = log_line.find('"', first_quote + 1)
        request = log_line[first_quote + 1:second_quote]
        
        # Split request into method and path
        request_parts = request.split(' ')
        method = request_parts[0] if len(request_parts) > 0 else None
        path = request_parts[1] if len(request_parts) > 1 else None
        
        # Extract status and size (after the request)
        after_request = log_line[second_quote + 1:].strip().split(' ')
        status_code = int(after_request[0]) if len(after_request) > 0 else None
        size = int(after_request[1]) if len(after_request) > 1 and after_request[1] != '-' else None
        
        # Extract referer (between 3rd and 4th quotes)
        third_quote = log_line.find('"', second_quote + 1)
        fourth_quote = log_line.find('"', third_quote + 1)
        referer = log_line[third_quote + 1:fourth_quote] if third_quote != -1 else None
        
        # Extract user agent (between 5th and 6th quotes)
        fifth_quote = log_line.find('"', fourth_quote + 1)
        sixth_quote = log_line.find('"', fifth_quote + 1)
        user_agent = log_line[fifth_quote + 1:sixth_quote] if fifth_quote != -1 else None
        
        # Parse timestamp
        try:
            timestamp = datetime.strptime(timestamp_str, '%d/%b/%Y:%H:%M:%S %z')
        except:
            timestamp = None
        
        return {
            'ip_address': ip_address,
            'timestamp': timestamp,
            'method': method,
            'path': path,
            'status_code': status_code,
            'response_size': size,
            'referer': referer if referer != '-' else None,
            'user_agent': user_agent
        }
    except Exception as e:
        print(f"Failed to parse: {log_line[:50]}... Error: {e}")
        return None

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
        parsed = parse_log_line_simple(log_line)
        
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
    
    print(f"✅ Parsed: {parsed_count}, ❌ Failed: {failed_count}")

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
