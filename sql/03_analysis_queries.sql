-- 03_analysis_queries.sql : one query per business question.
-- Each query starts with a "-- name:" line. Run with: python src/run_queries.py

-- name: Q1 Overall performance (BQ1)
SELECT COUNT(*) AS total_records,
       ROUND(AVG(G1),2) AS avg_g1, ROUND(AVG(G2),2) AS avg_g2, ROUND(AVG(G3),2) AS avg_g3,
       MIN(G3) AS min_g3, MAX(G3) AS max_g3
FROM v_student_performance;

-- name: Q2 Pass and fail percentage, threshold G3 >= 10 (BQ3)
SELECT pass_status, COUNT(*) AS records,
       ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM v_student_performance), 2) AS percentage
FROM v_student_performance
GROUP BY pass_status ORDER BY pass_status DESC;

-- name: Q3 Performance category distribution (BQ4)
SELECT performance_category, COUNT(*) AS records,
       ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM v_student_performance), 2) AS percentage
FROM v_student_performance
GROUP BY performance_category
ORDER BY MIN(G3) DESC;

-- name: Q4 Average final grade by absence band (BQ5)
SELECT absence_band, COUNT(*) AS records, ROUND(AVG(G3),2) AS avg_g3,
       ROUND(100.0 * SUM(low_performing) / COUNT(*), 2) AS pct_low_performing
FROM v_student_performance
GROUP BY absence_band
ORDER BY MIN(absences);

-- name: Q5 Low-performing records by school and sex (BQ6)
SELECT school, sex, COUNT(*) AS records, SUM(low_performing) AS low_performing,
       ROUND(100.0 * SUM(low_performing) / COUNT(*), 2) AS pct_low_performing
FROM v_student_performance
GROUP BY school, sex ORDER BY school, sex;

-- name: Q6 Average grades by study time (BQ7)
SELECT studytime, COUNT(*) AS records, ROUND(AVG(G3),2) AS avg_g3,
       ROUND(100.0 * SUM(low_performing) / COUNT(*), 2) AS pct_low_performing
FROM v_student_performance GROUP BY studytime ORDER BY studytime;

-- name: Q7 Average grades by past failures (BQ7)
SELECT failures, COUNT(*) AS records, ROUND(AVG(G3),2) AS avg_g3,
       ROUND(100.0 * SUM(low_performing) / COUNT(*), 2) AS pct_low_performing
FROM v_student_performance GROUP BY failures ORDER BY failures;

-- name: Q8 Average final grade by school (BQ7)
SELECT school, COUNT(*) AS records, ROUND(AVG(G3),2) AS avg_g3,
       ROUND(100.0 * SUM(low_performing) / COUNT(*), 2) AS pct_low_performing
FROM v_student_performance GROUP BY school ORDER BY school;

-- name: Q9 Average final grade by wish to take higher education (BQ7)
SELECT higher, COUNT(*) AS records, ROUND(AVG(G3),2) AS avg_g3
FROM v_student_performance GROUP BY higher ORDER BY higher;

-- name: Q10 Average grade at each assessment period (G1, G2, G3)
SELECT 'G1' AS period, ROUND(AVG(G1),2) AS average FROM students
UNION ALL SELECT 'G2', ROUND(AVG(G2),2) FROM students
UNION ALL SELECT 'G3', ROUND(AVG(G3),2) FROM students;

-- name: Q11 First 10 low-performing records (lowest final grade first)
SELECT record_no, school, sex, age, studytime, failures, absences, G1, G2, G3
FROM v_student_performance
WHERE low_performing = 1
ORDER BY G3, record_no LIMIT 10;
