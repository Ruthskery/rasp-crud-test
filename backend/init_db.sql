-- Run as postgres superuser:
--   sudo -u postgres psql -f init_db.sql

-- Create database
CREATE DATABASE testdb OWNER omen;

-- Connect to the new database
\c testdb

-- Grant schema privileges
GRANT ALL ON SCHEMA public TO omen;

-- Create tasks table
CREATE TABLE IF NOT EXISTS tasks (
    id   SERIAL PRIMARY KEY,
    title TEXT    NOT NULL,
    done  BOOLEAN NOT NULL DEFAULT FALSE
);

-- Transfer table ownership
ALTER TABLE tasks OWNER TO omen;
