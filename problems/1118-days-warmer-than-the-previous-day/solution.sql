-- your query
SELECT w1.recorded_on
FROM  weather w1
JOIN weather w2 
    ON w1.recorded_on = w2.recorded_on + INTERVAL '1 day'
WHERE w1.temperature > w2.temperature
ORDER BY recorded_on ASC ;
