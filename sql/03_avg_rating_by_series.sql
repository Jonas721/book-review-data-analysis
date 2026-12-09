SELECT 
	ROUND(AVG(`Star Rating`), 1) AS "Average Rating by Series",
    Series
FROM
	reviews
WHERE
	Series != ""
GROUP BY
	Series
ORDER BY
	`Average Rating by Series` DESC
;