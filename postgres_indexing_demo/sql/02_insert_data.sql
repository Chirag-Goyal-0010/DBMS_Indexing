INSERT INTO employees (name, age, department, bio)
SELECT
    'Employee ' || g,
    (RANDOM() * 50 + 20)::INT,
    CASE WHEN g % 3 = 0 THEN 'HR'
         WHEN g % 3 = 1 THEN 'IT'
         ELSE 'Finance' END,
    'This is bio text for employee ' || g
FROM generate_series(1, 100000) g;
