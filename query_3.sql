SELECT gr.id, gr.name, ROUND(AVG(g.grade), 2) AS avg_grade
FROM grades AS g
JOIN students AS s ON s.id = g.student_id
JOIN groups AS gr ON gr.id = s.group_id
WHERE g.subject_id = 3
GROUP BY gr.id, gr.name
ORDER BY avg_grade DESC;