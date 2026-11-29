-- your query
SELECT DATE_TRUNC('month', review_date) as month , product_id , ROUND(AVG(stars), 2) as avg_stars 
FROM reviews 
GROUP BY DATE_TRUNC('month', review_date) , product_id ;

