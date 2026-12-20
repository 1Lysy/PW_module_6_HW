SELECT DISTINCT sb.id, sb.name
FROM subjects AS sb
JOIN grades AS g ON g.subject_id = sb.id
WHERE g.student_id = 1;