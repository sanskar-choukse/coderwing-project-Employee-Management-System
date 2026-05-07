# Employee Management System

A desktop application built with Python Tkinter and MySQL for managing employee records.

## Features

1. **Add Employee** - Add new employees with name, position, salary, and department
2. **Remove Employee** - Delete selected employees from the database
3. **Promote Employee** - Update employee position and salary
4. **Display Employees** - View all employees in a table format

## Requirements

- Python 3.x
- MySQL Server
- Required Python packages:
  - tkinter (usually comes with Python)
  - mysql-connector-python

## Installation

1. Install MySQL Server if not already installed

2. Install required Python package:
```bash
pip install mysql-connector-python
```

3. Set up the database:
   - Open MySQL command line or MySQL Workbench
   - Run the SQL commands from `setup_database.sql`
   - Or manually create the database:
     ```sql
     CREATE DATABASE employee_db;
     ```

4. Update database credentials in `main.py`:
   - Change the `password` field in the `connect_database()` method to your MySQL password
   - Default user is 'root', change if needed

## Usage

Run the application:
```bash
python main.py
```

### How to Use:

- **Add Employee**: Fill in all fields and click "Add Employee"
- **Remove Employee**: Select an employee from the table and click "Remove Employee"
- **Promote Employee**: Select an employee, modify position/salary fields, and click "Promote Employee"
- **Display Employees**: Click to refresh the employee list
- **Clear Fields**: Clear all input fields

## Database Configuration

Default settings:
- Host: localhost
- User: root
- Password: (empty - change this!)
- Database: employee_db

## Troubleshooting

If you get a database connection error:
1. Ensure MySQL server is running
2. Verify your MySQL username and password in `main.py`
3. Make sure the `employee_db` database exists
4. Check that mysql-connector-python is installed correctly
