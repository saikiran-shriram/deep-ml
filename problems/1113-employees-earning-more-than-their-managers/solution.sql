-- your query
SELECT name 
FROM employees as e
WHERE salary > ( 
    SELECT salary 
    FROM employees AS m 
    WHERE m.id = e.manager_id
) ;
