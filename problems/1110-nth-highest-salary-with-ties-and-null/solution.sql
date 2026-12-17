WITH ranked AS (
    SELECT salary,
           DENSE_RANK() OVER (
               ORDER BY salary DESC
           ) AS rnk
    FROM (
        SELECT DISTINCT salary
        FROM employee
        WHERE salary IS NOT NULL
    ) AS distinct_salaries
)
SELECT (
    SELECT salary
    FROM ranked
    WHERE rnk = 3
) AS nth_salary;