-- MySQL Database Setup for Resume Screening System

CREATE DATABASE IF NOT EXISTS resume_screening;

USE resume_screening;

CREATE TABLE IF NOT EXISTS candidates (
    id INT PRIMARY KEY AUTO_INCREMENT,
    filename VARCHAR(255) NOT NULL,
    score FLOAT NOT NULL,
    rank INT NOT NULL,
    method VARCHAR(50) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Sample Job Description for Testing:
-- "We are looking for a Python Developer with experience in Flask, machine learning, and database management. 
-- The ideal candidate should have strong skills in Python programming, web development, and data processing. 
-- Experience with scikit-learn, NLTK, and MySQL is a plus. 
-- Responsibilities include building web applications, implementing ML models, and managing databases."