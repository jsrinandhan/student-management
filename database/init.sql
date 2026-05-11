-- Student Management Database Schema
-- Run this script to create the database and table

CREATE DATABASE IF NOT EXISTS student_management;
USE student_management;

CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(20) NOT NULL,
    date_of_birth DATE NOT NULL,
    address TEXT NOT NULL,
    course VARCHAR(100) NOT NULL,
    year INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Insert sample data (optional)
INSERT INTO students (first_name, last_name, email, phone, date_of_birth, address, course, year) VALUES
('John', 'Doe', 'john.doe@example.com', '123-456-7890', '2000-01-15', '123 Main St, City, State', 'Computer Science', 3),
('Jane', 'Smith', 'jane.smith@example.com', '098-765-4321', '2001-05-20', '456 Oak Ave, Town, State', 'Engineering', 2),
('Mike', 'Johnson', 'mike.johnson@example.com', '555-123-4567', '2000-12-10', '789 Pine Rd, Village, State', 'Business Administration', 4);
