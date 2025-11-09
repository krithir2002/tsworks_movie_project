#Name:Krithi
# etl.py
# small ETL program for movie data

import os
import time
import pandas as pd
import requests
from sqlalchemy import create_engine
from dotenv import load_dotenv

# load api key
load_dotenv()
API_KEY = os.getenv("OMDB_API_KEY")

if not API_KEY:
    print("API key not found, check .env file")
    exit()
else:
    print("api key loaded")

# connect to database
engine = create_engine("sqlite:///movies.db", echo=False)
print("connected to sqlite")

# read csv files
try:
    movies = pd.read_csv("movies.csv")
    ratings = pd.read_csv("ratings.csv")
    print("csv files read ok")
except Exception as e:
    print("error reading csv:", e)

print(movies.head())  # just to see first few rows

# get movie details from omdb
def get_movie_details(title):
    try:
        params = {"t": title, "apikey": API_KEY}
        r = requests.get("http://www.omdbapi.com/", params=params)
        d = r.json()
        if d.get("Response") == "True":
            return {
                "director": d.get("Director", ""),
                "plot": d.get("Plot", ""),
                "box_office": d.get("BoxOffice", ""),
                "year": d.get("Year", "")
            }
        else:
            return {"director": "", "plot": "", "box_office": "", "year": ""}
    except Exception as e:
        print("problem fetching:", title, e)
        return {"director": "", "plot": "", "box_office": "", "year": ""}


movie_details = []
limit = 1000   # number of movies to fetch

for i, row in movies.head(limit).iterrows():
    name = row['title'].split(' (')[0]
    info = get_movie_details(name)
    movie_details.append({
        "movie_id": row['movieId'],
        "title": row['title'],
        "genres": row['genres'],
        "director": info["director"],
        "plot": info["plot"],
        "box_office": info["box_office"],
        "year": info["year"]
    })
    print("fetched:", name)
    time.sleep(0.2)


# make dataframe and clean nulls
enriched = pd.DataFrame(movie_details)
enriched.fillna("", inplace=True)
ratings.fillna(0, inplace=True)

print("cleaned data, loading into db...")

try:
    enriched.to_sql("movies", engine, if_exists="replace", index=False)
    ratings.to_sql("ratings", engine, if_exists="replace", index=False)
    print("data loaded to sqlite")
except Exception as e:
    print("error while saving:", e)

print("etl done")
#end of script
