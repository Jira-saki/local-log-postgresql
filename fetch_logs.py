#!/usr/bin/env python3
"""
Fetch web logs from a URL and store in PostgreSQL
"""
import os
import requests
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

def fetch_logs(source):
    """Fetch logs from URL or local file"""
    # Check if it's a local file
    if os.path.exists(source):
        print(f"Reading logs from local file: {source}...")
        with open(source, 'r') as f:
            return [line.strip() for line in f if line.strip()]
    
    # Otherwise treat as URL
    print(f"Fetching logs from URL: {source}...")
    response = requests.get(source, timeout=30)
    response.raise_for_status()
    return response.text.strip().split('\n')

def insert_raw_logs(conn, logs):
    """Insert raw log lines into database"""
    cursor = conn.cursor()
    print(f"Inserting {len(logs)} raw log entries...")
    
    for log_line in logs:
        if log_line.strip():
            cursor.execute(
                "INSERT INTO raw_logs (log_line) VALUES (%s)",
                (log_line,)
            )
    
    conn.commit()
    cursor.close()
    print("Raw logs inserted successfully!")

def main():
    log_source = os.getenv('LOG_URL')
    
    if not log_source:
        print("Error: LOG_URL not set in .env file")
        print("Set it to a URL or local file path (e.g., sample_logs.txt)")
        return
    
    try:
        # Fetch logs
        logs = fetch_logs(log_source)
        
        # Connect to database
        conn = get_db_connection()
        
        # Insert raw logs
        insert_raw_logs(conn, logs)
        
        conn.close()
        print("Done!")
        
    except Exception as e:
        print(f"Error: {e}")
        raise

if __name__ == "__main__":
    main()
