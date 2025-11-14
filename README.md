# Web Logs ETL Pipeline

A data engineering project to practice SQL and ETL by fetching web server logs and loading them into PostgreSQL.

## Project Structure

- `docker-compose.yml` - PostgreSQL database setup
- `init.sql` - Database schema initialization
- `fetch_logs.py` - Fetch logs from URL and store raw data
- `parse_logs.py` - Parse raw logs into structured format
- `queries.sql` - Sample analytical queries

## Setup

1. **Copy environment file:**
   ```bash
   cp .env.example .env
   ```

2. **Start PostgreSQL (OrbStack/Docker):**
   ```bash
   docker-compose up -d
   ```

3. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Option 1: Python Scripts

1. **Fetch logs from website:**
   ```bash
   python fetch_logs.py
   ```

2. **Parse logs into structured format:**
   ```bash
   python parse_logs.py
   ```

3. **Run SQL queries:**
   ```bash
   docker exec -it logs_postgres psql -U dataeng -d logs_db -f /path/to/queries.sql
   ```
   
   Or connect with psql:
   ```bash
   docker exec -it logs_postgres psql -U dataeng -d logs_db
   ```

### Option 2: Jupyter Notebook (Interactive Practice)

1. **Start Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Open `practice.ipynb`** and run cells interactively to:
   - Fetch and parse logs
   - Write SQL queries
   - Visualize data with pandas and matplotlib
   - Practice Python and SQL together

## Database Schema

- `raw_logs` - Stores raw log lines as ingested
- `parsed_logs` - Structured log data with parsed fields

## Sample Queries

Check `queries.sql` for analytical queries including:
- Request counts by status code
- Top requested paths
- Traffic patterns by time
- Error analysis
- User agent statistics

## Next Steps

- Add more data sources
- Create views for common queries
- Build aggregation tables
- Add data quality checks
- Schedule automated runs with cron
