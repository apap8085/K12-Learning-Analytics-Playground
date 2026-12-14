-- 1. Average score by grade
SELECT grade_level, ROUND(AVG(average_score),1) AS avg_score
FROM students GROUP BY grade_level ORDER BY grade_level;

-- 2. Performance by engagement
SELECT engagement_status, COUNT(*) AS learners, ROUND(AVG(average_score),1) AS avg_score
FROM students GROUP BY engagement_status ORDER BY avg_score DESC;

-- 3. Learners requiring review under demo rule
SELECT COUNT(*) AS learners_to_review FROM students
WHERE attendance_rate < 70 OR average_score < 55 OR course_completion_rate < 55;

-- 4. Course completion ranking
SELECT course_name, completion_rate FROM courses ORDER BY completion_rate DESC;

-- 5. Event counts by activity
SELECT activity_type, COUNT(*) AS event_count FROM engagement_events
GROUP BY activity_type ORDER BY event_count DESC;
