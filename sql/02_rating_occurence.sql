SELECT 
    (SELECT COUNT(Title) FROM reviews) AS "total reviews",
    (SELECT COUNT(Title) FROM reviews WHERE `Star Rating` = 10) AS "10 star reviews",
    (SELECT COUNT(Title) FROM reviews WHERE `Star Rating` = 9) AS "9 star reviews",
    (SELECT COUNT(Title) FROM reviews WHERE `Star Rating` = 8) AS "8 star reviews",
    (SELECT COUNT(Title) FROM reviews WHERE `Star Rating` = 7) AS "7 star reviews",
    (SELECT COUNT(Title) FROM reviews WHERE `Star Rating` = 6) AS "6 star reviews",
    (SELECT COUNT(Title) FROM reviews WHERE `Star Rating` = 5) AS "5 star reviews",
    (SELECT COUNT(Title) FROM reviews WHERE `Star Rating` = 4) AS "4 star reviews",
    (SELECT COUNT(Title) FROM reviews WHERE `Star Rating` = 3) AS "3 star reviews",
    (SELECT COUNT(Title) FROM reviews WHERE `Star Rating` = 2) AS "2 star reviews",
    (SELECT COUNT(Title) FROM reviews WHERE `Star Rating` = 1) AS "1 star reviews"
FROM 
	reviews
LIMIT
	1
;