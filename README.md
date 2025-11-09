# Movie Data Pipeline – Assignment

## Overview
This is my data engineering assignment for TSWorks.  
The task was to build a small ETL pipeline that reads movie data from CSV files, fetches more details from the OMDb API, cleans it and stores everything in a SQLite database.  
After loading the data, I also wrote SQL queries to find highest rated movie, top genres, etc.

---

## How to Run
1. Create a virtual environment:
python -m venv venv
venv\Scripts\activate

2. Install dependencies:
pip install pandas sqlalchemy requests python-dotenv

3. Add  API key in a `.env` file:
OMDB_API_KEY=api_key_here

4. Run the ETL script:
python etl.py

5. Open the `movies.db` file using DB Browser to see the tables.

---

## Files
- **etl.py** – Reads CSVs, enriches movie data using OMDb API, and loads into SQLite.
- **schema.sql** – SQL schema for movies and ratings tables.
- **queries.sql** – SQL queries for analysis.
- **movies.db** – Database created after ETL run.

---

## Challenges
- Faced module import errors first (like pandas not found) and fixed by installing dependencies.
- Some movies didn’t return data from OMDb API, so few director and year fields are empty.
- SQLite was chosen for simplicity, no server setup needed.

---

## Output
After successful ETL run, two tables are created:
- `movies`
- `ratings`

By running `queries.sql`, we get:
- Highest rated movie  
- Top genres by rating  
- Director with most movies  
- Average rating by year  

---

## Author
**Krithi**