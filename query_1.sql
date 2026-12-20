SELECT s.id, s.fullname, ROUND(AVG(g.grade), 2) AS avg_grade
FROM grades AS g
JOIN students AS s ON s.id = g.student_id
GROUP BY s.id, s.fullname
ORDER BY avg_grade DESC
LIMIT 5;