CREATE INDEX idx_age_btree ON employees(age);

EXPLAIN ANALYZE SELECT * FROM employees WHERE age > 40;
