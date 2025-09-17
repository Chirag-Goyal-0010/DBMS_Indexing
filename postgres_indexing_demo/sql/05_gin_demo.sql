CREATE INDEX idx_bio_gin ON employees USING GIN(to_tsvector('english', bio));

EXPLAIN ANALYZE SELECT * FROM employees
WHERE to_tsvector('english', bio) @@ to_tsquery('bio & employee');
