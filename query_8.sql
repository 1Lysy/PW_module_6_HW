SELECT ROUND(AVG(g.grade), 2) AS avg_grade
FROM grades AS g
JOIN subjects AS sb ON sb.id = g.subject_id
JOIN teachers AS t ON t.id = sb.teacher_id
WHERE t.id = 1;