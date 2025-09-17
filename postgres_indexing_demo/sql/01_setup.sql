CREATE DATABASE indexing_demo;
\c indexing_demo;

-- Example table
CREATE TABLE employees (
    id SERIAL PRIMARY KEY,
    name TEXT,
    age INT,
    department TEXT,
    bio TEXT
);
