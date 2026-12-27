CREATE DATABASE IF NOT EXISTS jobshield;
USE jobshield;

CREATE TABLE IF NOT EXISTS predictions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    job_title VARCHAR(255),
    employment_type VARCHAR(50),
    prediction INT,
    red_flags INT,
    analyzed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);