# Employee Management App

## Overview
This is a menu-driven CLI application for managing employees, with data stored in a CSV file. It supports adding, editing, deleting, and listing employees, with validation and error handling.

## How to Run

1. Make sure you have Python 3 installed.
2. Open a terminal and navigate to the project directory.
3. To run the main application:

    ```sh
    python EmployeeApp.py
    ```

4. To run the Employee class tests (logs errors to `employee_test.log`):

    ```sh
    python employee.py
    ```

## Files
- `EmployeeApp.py`: Main CLI application
- `employee.py`: Employee class and validation logic
- `employee_io.py`: Functions for loading, saving, and managing employees
- `.prompt/dev_notes.md`: Log of all prompt steps and notes
- `employee_data.csv`: Employee data (created automatically)
- `employee_test.log`: Error log for Employee class tests
