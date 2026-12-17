-- your query
WITH distinct_salaries AS (
    SELECT DISTINCT salary
    FROM employee
    WHERE salary IS NOT NULL
),ranked AS (
    SELECT salary , 
    DENSE_RANK() OVER ( 
        ORDER BY salary DESC 
        ) as rnk 
    FROM distinct_salaries 
)
SELECT (
    SELECT salary
    FROM ranked
    WHERE rnk = 3
) AS nth_salary;

