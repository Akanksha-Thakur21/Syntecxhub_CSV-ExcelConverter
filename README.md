## CSV to Excel Converter

 ## Internship Project – Syntecxhub

This project is developed as part of my internship at Syntecxhub.

## Overview

This is a simple Python project that converts a CSV file into an Excel file after cleaning the data.

It reads student data, handles missing values, and generates a structured Excel file.

## Technologies Used

- Python 
- pandas
- openpyxl

## Project Files

- "converter.py" → Main Python script
- "students.csv" → Input data file
- "students.xlsx" → Output Excel file

##Input (CSV Example)

Name,Marks,Date
Akanksha,90,12-02-2024
Ravi,,13-02-2024
Anjali,85,

## How It Works

1. Reads data from CSV file
2. Handles missing values:
   - Marks → 0
   - Date → "Not Available"
3. Converts data into Excel format

## How to Run

Step 1: Install dependencies

pip install pandas openpyxl

Step 2: Run the program

python converter.py

## Output

- Generates "students.xlsx"
- Clean and formatted Excel file

## Features

- Data cleaning
- CSV to Excel conversion
- Beginner-friendly implementation

## Learning Outcomes

- Learned how to use pandas for data processing
- Understood file handling in Python
- Gained experience in real-world data cleaning
