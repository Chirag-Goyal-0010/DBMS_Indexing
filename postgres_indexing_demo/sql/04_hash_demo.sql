CREATE INDEX idx_department_hash ON employees USING HASH(department);

EXPLAIN ANALYZE SELECT * FROM employees WHERE department = 'IT';
