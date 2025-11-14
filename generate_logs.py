#!/usr/bin/env python3
"""
Generate fake Apache-style web logs for testing
"""
import random
from datetime import datetime, timedelta

# Sample data
IPS = ['192.168.1.1', '10.0.0.5', '172.16.0.10', '203.0.113.45', '198.51.100.23']
METHODS = ['GET', 'POST', 'PUT', 'DELETE']
PATHS = ['/index.html', '/api/users', '/api/products', '/login', '/dashboard', '/images/logo.png', '/css/style.css']
STATUS_CODES = [200, 200, 200, 201, 301, 404, 500, 503]
USER_AGENTS = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
    'Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X) AppleWebKit/605.1.15'
]

def generate_log_line(timestamp):
    """Generate a single Apache log line"""
    ip = random.choice(IPS)
    ts = timestamp.strftime('%d/%b/%Y:%H:%M:%S +0000')
    method = random.choice(METHODS)
    path = random.choice(PATHS)
    status = random.choice(STATUS_CODES)
    size = random.randint(200, 50000)
    referer = random.choice(['-', 'https://google.com', 'https://example.com'])
    user_agent = random.choice(USER_AGENTS)
    
    return f'{ip} - - [{ts}] "{method} {path} HTTP/1.1" {status} {size} "{referer}" "{user_agent}"'

def generate_logs(num_logs=1000, output_file='sample_logs.txt'):
    """Generate multiple log entries"""
    print(f"Generating {num_logs} log entries...")
    
    start_time = datetime.now() - timedelta(days=7)
    
    with open(output_file, 'w') as f:
        for i in range(num_logs):
            timestamp = start_time + timedelta(seconds=random.randint(0, 604800))
            log_line = generate_log_line(timestamp)
            f.write(log_line + '\n')
    
    print(f"Logs written to {output_file}")

if __name__ == "__main__":
    generate_logs(1000)
