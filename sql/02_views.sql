-- 02_views.sql : derived fields using the APPROVED business rules.
--   Pass            : G3 >= 10          Fail : G3 < 10
--   Low-performing  : G3 < 10  (same as Fail)
--   Performance category (from G3):
--     Excellent 16-20 | Very Good 14-15 | Good 12-13 | Sufficient 10-11 | Fail 0-9
--   Absence band: 0 | 1-5 | 6-10 | 11+   (our own grouping for analysis)
CREATE VIEW v_student_performance AS
SELECT s.*,
    CASE WHEN G3 >= 10 THEN 'Pass' ELSE 'Fail' END AS pass_status,
    CASE WHEN G3 >= 16 THEN 'Excellent'
         WHEN G3 >= 14 THEN 'Very Good'
         WHEN G3 >= 12 THEN 'Good'
         WHEN G3 >= 10 THEN 'Sufficient'
         ELSE 'Fail' END AS performance_category,
    CASE WHEN G3 < 10 THEN 1 ELSE 0 END AS low_performing,
    CASE WHEN absences = 0 THEN '0'
         WHEN absences <= 5 THEN '1-5'
         WHEN absences <= 10 THEN '6-10'
         ELSE '11+' END AS absence_band
FROM students s;
