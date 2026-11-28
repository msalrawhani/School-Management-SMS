-- ==========================================================
-- School Management System (SMS) - Relational Database Schema
-- ==========================================================

CREATE DATABASE IF NOT EXISTS school_sms;
USE school_sms;

-- 1. Staff & Users Table (RBAC Security)
CREATE TABLE Staff_Users (
    user_id INT PRIMARY KEY AUTO_INCREMENT,
    full_name VARCHAR(100) NOT NULL,
    role ENUM('School Admin', 'Teacher', 'Accountant', 'Registrar') NOT NULL,
    department VARCHAR(50),
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. Students Table
CREATE TABLE Students (
    student_id INT PRIMARY KEY AUTO_INCREMENT,
    full_name VARCHAR(100) NOT NULL,
    date_of_birth DATE NOT NULL,
    gender ENUM('Male', 'Female') NOT NULL,
    guardian_name VARCHAR(100) NOT NULL,
    guardian_phone VARCHAR(20) NOT NULL,
    enrollment_date DATE DEFAULT (CURRENT_DATE)
);

-- 3. Classes & Sections Table
CREATE TABLE Classes_Sections (
    class_id INT PRIMARY KEY AUTO_INCREMENT,
    grade_level VARCHAR(20) NOT NULL,
    section_name VARCHAR(10) NOT NULL,
    homeroom_teacher_id INT,
    academic_year VARCHAR(15) NOT NULL,
    FOREIGN KEY (homeroom_teacher_id) REFERENCES Staff_Users(user_id)
);

-- 4. Subjects Table
CREATE TABLE Subjects (
    subject_id INT PRIMARY KEY AUTO_INCREMENT,
    subject_name VARCHAR(100) NOT NULL,
    subject_code VARCHAR(20) UNIQUE NOT NULL,
    credit_hours INT NOT NULL,
    teacher_id INT NOT NULL,
    FOREIGN KEY (teacher_id) REFERENCES Staff_Users(user_id)
);

-- 5. Grades & Transcripts Table
CREATE TABLE Grades (
    grade_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    subject_id INT NOT NULL,
    exam_score DECIMAL(5, 2) NOT NULL CHECK (exam_score BETWEEN 0 AND 100),
    letter_grade CHAR(2),
    recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES Students(student_id),
    FOREIGN KEY (subject_id) REFERENCES Subjects(subject_id)
);

-- 6. Daily Attendance Table
CREATE TABLE Attendance (
    attendance_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    class_id INT NOT NULL,
    attendance_date DATE NOT NULL,
    status ENUM('Present', 'Absent', 'Late', 'Excused') NOT NULL,
    FOREIGN KEY (student_id) REFERENCES Students(student_id),
    FOREIGN KEY (class_id) REFERENCES Classes_Sections(class_id)
);

-- 7. Tuition Fees & Billing Table
CREATE TABLE Tuition_Fees (
    fee_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    total_tuition DECIMAL(10, 2) NOT NULL,
    amount_paid DECIMAL(10, 2) DEFAULT 0.00,
    payment_status ENUM('Unpaid', 'Partial', 'Paid') DEFAULT 'Unpaid',
    due_date DATE NOT NULL,
    FOREIGN KEY (student_id) REFERENCES Students(student_id)
);
