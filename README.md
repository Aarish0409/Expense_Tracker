# Expense Tracker

A console-based Expense Tracker application built using Python and MySQL.

## Features

- User Registration
- Secure Login System
- Password Hashing
- Add Income and Expense
- View Transactions
- Update Transactions
- Delete Transactions
- Total Income Report
- Total Expense Report
- Current Balance Calculation
- Category-wise Expense Report

## Technologies Used

- Python
- MySQL
- mysql-connector-python
- Werkzeug

## Project Structure

Expense_Tracker
│
├── main.py
├── db.py
├── requirements.txt
├── README.md
│
└── modules
    ├── auth.py
    ├── transaction.py
    └── reports.py

## How to Run

### 1. Install Required Packages

pip install -r requirements.txt

### 2. Setup Database

Create a MySQL database:

CREATE DATABASE expense_tracker;

### 3. Update Database Credentials

Open `db.py` and update MySQL credentials according to your system.

### 4. Run Application

python main.py

## Application Modules

### Authentication Module (`auth.py`)

Handles:
- User Registration
- Email Validation
- Password Validation
- Password Hashing
- User Login

### Transaction Module (`transaction.py`)

Handles:
- Adding Income and Expense
- Viewing Transactions
- Updating Transactions
- Deleting Transactions

### Reports Module (`reports.py`)

Handles:
- Total Income Report
- Total Expense Report
- Current Balance Calculation
- Category-wise Expense Reports

## Security Features

- Passwords are stored using hashing.
- User data is validated before storing.
- Users can access only their own transactions.

## Future Improvements

- GUI Interface
- Monthly Expense Charts
- Export Reports to PDF/Excel
- Budget Management System

## Author

Aarish