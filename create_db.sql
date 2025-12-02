
\set dbName 'sql_python_lab'

-- Create fresh database
DROP DATABASE IF EXISTS :dbName;
CREATE DATABASE :dbName;

\c :dbName

BEGIN;
  -- Drop tables if they exist
  DROP TABLE IF EXISTS companies CASCADE;
  DROP TABLE IF EXISTS users;

  -- Create tables

  -- Create companies table
  CREATE TABLE companies (
      id SERIAL PRIMARY KEY,
      name VARCHAR(255) NOT NULL,
      website VARCHAR(255)
  );
  -- Set the company id's to start at 1001
  ALTER SEQUENCE companies_id_seq RESTART WITH 1001;

  -- Create employees table with company relationship
  CREATE TABLE employees (
      id SERIAL PRIMARY KEY,
      first_name VARCHAR(50) NOT NULL,
      last_name VARCHAR(50) NOT NULL,
      age INTEGER,
      email VARCHAR(100) NOT NULL UNIQUE,
      company_id INTEGER,
      FOREIGN KEY (company_id) REFERENCES companies(id)
  );
  -- Set the user id's to start at 1001
  ALTER SEQUENCE employees_id_seq RESTART WITH 1001;

COMMIT;