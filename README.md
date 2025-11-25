📘 GradeBook Analyzer – Python Mini Project

A simple and interactive Python CLI application that allows users to enter student marks, analyze performance using statistics, assign grades, and list pass/fail students.

🧾 Project Information

Mini Project Assignment: GradeBook Analyzer
Name: Ankit Kumar
Roll No: 2501730109
Date: 16 November 2025

📖 Overview

The GradeBook Analyzer is a Python program designed to help users collect and analyze students’ marks. It supports:

Manual data entry

Basic statistical calculations (average, median, max, min)

Grade assignment

Pass/Fail segregation

A final printable result table

This tool is especially useful for teachers, students, and data enthusiasts learning Python.

✨ Features

✔️ Supports manual student data entry

✔️ Calculates average, median, maximum, and minimum marks

✔️ Assigns grades (A, B, C, D, F) based on score ranges

✔️ Counts the number of students in each grade

✔️ Filters passed and failed students using list comprehension

✔️ Displays a clean table of results

📊 Grading Rules
Marks Range	Grade
90–100	A
80–89	B
70–79	C
60–69	D
Below 60	F
🛠️ How It Works
1️⃣ Data Input

The user chooses:

1 → Load data from CSV

0 → Enter student names and marks manually

(Manual mode continues until the user enters 0 to stop.)

2️⃣ Statistical Analysis

The program computes:

Average Marks

Median Marks

Maximum Score

Minimum Score

3️⃣ Grade Assignment

Each student receives a grade based on their marks.

4️⃣ Pass/Fail Classification

Using Python list comprehension:

Passed → marks ≥ 40

Failed → marks < 40

5️⃣ Output Table

A neat summary table displays:

Name    Marks   Grade
----------------------------
John    85      B
Riya    92      A
Aman    57      F

📂 Code Requirements

Python 3.x

No external libraries required

▶️ Running the Program

Execute the script using:

python gradebook_analyzer.py


Follow on-screen instructions to enter data and view results.

📄 Sample Output
<-----------Welcome fellow problem solver---------------->
Enter your option: 0
Enter Student Name: Riya
Enter Student Marks: 92
Enter 1 to continue or 0 to exit: 1
Enter Student Name: Aman
Enter Student Marks: 57
Enter 1 to continue or 0 to exit: 0

the average marks of students is: 74.5
the median marks of students is: 74.5
the maximum marks of students is: 92
the minimum marks of students is: 57
{'Riya': 'A', 'Aman': 'F'}
A:      1
B:      0
C:      0
D:      0
F:      1
Number of passed students: 1
Passed students: ['Riya']
Number of failed students: 1
Failed students: ['Aman']

Name    Marks   Grade
----------------------------
Riya    92      A
Aman    57      F

📚 Learning Outcomes

This project helps you practice:

Dictionaries

Loops

Functions

Conditional statements

List comprehension

Sorting and statistics

CLI user interaction

Data representation

👤 Author

Ankit Kumar
GradeBook Analyzer – Mini Project
