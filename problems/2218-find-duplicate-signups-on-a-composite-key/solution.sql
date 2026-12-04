-- Duplicated (email, signup_date) keys
SELECT email , signup_date , count(*) as copies , count(*) -1 as extra_rows
FROM  signups
GROUP BY signup_date , email 
HAVING COUNT(*) >= 2 ;
