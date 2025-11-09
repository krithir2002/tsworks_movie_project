-- queries.sql
-- Task 5: Basic analytical queries on movie database

-- 1. Highest rated movie
SELECT m.title, ROUND(AVG(r.rating), 2) AS avg_rating
FROM movies m
JOIN ratings r ON m.movie_id = r.movieId
GROUP BY m.movie_id
ORDER BY avg_rating DESC
LIMIT 1;


-- 2. Top 5 genres by average rating
SELECT m.genres, ROUND(AVG(r.rating), 2) AS avg_rating
FROM movies m
JOIN ratings r ON m.movie_id = r.movieId
GROUP BY m.genres
ORDER BY avg_rating DESC
LIMIT 5;


-- 3. Director with the most movies
SELECT m.director, COUNT(*) AS movie_count
FROM movies m
GROUP BY m.director
ORDER BY movie_count DESC
LIMIT 5;




-- 4. Average rating per year
SELECT m.year, ROUND(AVG(r.rating), 2) AS avg_rating
FROM movies m
JOIN ratings r ON m.movie_id = r.movieId
GROUP BY m.year
ORDER BY m.year ASC
LIMIT 10;


