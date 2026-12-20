SELECT s.fullname, g.grade, g.subject_id
FROM grades AS g
JOIN students AS s ON s.id = g.student_id
WHERE g.subject_id = 3 AND g.id = 1