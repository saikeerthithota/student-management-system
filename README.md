# Student Management System

A web-based Student Management System developed using Flask and MySQL.

## About The Project

This project is designed to manage student records and academic performance digitally.  
It allows users to perform CRUD operations on student data and automatically calculate total marks, percentage, and grade.

The system provides separate sections for student management and academic management.

## Features

Student Operations:
- Add Student
- View Student
- Update Student
- Delete Student

Academic Section:
- Add Subject-wise Marks
- Automatic Total Calculation
- Automatic Percentage Calculation
- Automatic Grade Assignment
- View Individual Results
- View All Results
- Class Toppers
- School Toppers

## Technologies Used

- Python
- Flask
- MySQL
- HTML
- CSS

## Database Tables

Students:
- rollno (Primary Key)
- sname
- class

Marks:
- rollno (Primary & Foreign Key)
- subject1 to subject5
- total
- percentage
- grade

## How to Run

1. Install required packages:
   pip install flask  
   pip install mysql-connector-python  

2. Create database:
   CREATE DATABASE school_db;

3. Update MySQL credentials in app1.py

4. Run the project:
   python app1.py

5. Open in browser:
   http://127.0.0.1:5000

## Learning Outcomes

- Implemented CRUD operations using Flask
- Integrated MySQL database with Python
- Developed dynamic web pages using HTML & CSS
- Implemented automatic academic result calculation logic




