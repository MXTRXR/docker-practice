CREATE TABLE IF NOT EXISTS items (
    id SERIAL PRIMARY KEY,
    name VARCHAR(120) NOT NULL
);
INSERT INTO items (name)
SELECT 'Docker network test item'
WHERE NOT EXISTS (SELECT 1 FROM items);
