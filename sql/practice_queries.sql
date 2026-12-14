-- 1. Average score and attendance by grade
SELECT grade_level,
       ROUND(AVG(average_score), 1) AS avg_score,
       ROUND(AVG(attendance_rate), 1) AS avg_attendance,
       COUNT(*) AS learners
FROM students
GROUP BY grade_level
ORDER BY grade_level;

-- 2. Compare performance by engagement status
SELECT engagement_status,
       COUNT(*) AS learner_count,
       ROUND(AVG(average_score), 1) AS avg_score
FROM students
GROUP BY engagement_status
ORDER BY avg_score DESC;

-- 3. Course completion rate
SELECT course_name, enrolled_students, completed_students, completion_rate
FROM courses
ORDER BY completion_rate DESC;

-- 4. Activity mix
SELECT activity_type, COUNT(*) AS event_count,
       ROUND(AVG(duration_minutes), 1) AS avg_duration_minutes
FROM engagement_events
GROUP BY activity_type
ORDER BY event_count DESC;
