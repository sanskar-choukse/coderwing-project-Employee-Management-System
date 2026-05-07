-- Create database
CREATE DATABASE IF NOT EXISTS employee_db;

-- Use the database
USE employee_db;

-- Create employees table
CREATE TABLE IF NOT EXISTS employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    position VARCHAR(100) NOT NULL,
    salary DECIMAL(10, 2) NOT NULL,
    department VARCHAR(100) NOT NULL
);

-- Insert sample data (optional)
INSERT INTO employees (name, position, salary, department) VALUES
('John Doe', 'Software Engineer', 75000.00, 'IT'),
('Jane Smith', 'HR Manager', 65000.00, 'Human Resources'),
('Mike Johnson', 'Sales Executive', 55000.00, 'Sales'),
('Sarah Williams', 'Marketing Specialist', 60000.00, 'Marketing');
