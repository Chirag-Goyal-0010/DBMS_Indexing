CREATE EXTENSION IF NOT EXISTS pg_trgm;

CREATE INDEX idx_name_gist ON employees USING GiST (name gist_trgm_ops);

EXPLAIN ANALYZE SELECT * FROM employees WHERE name LIKE '%45%';
