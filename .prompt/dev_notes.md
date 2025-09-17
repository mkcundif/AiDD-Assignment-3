# dev_notes.md

## Step 1: Create a new folder and initialize a GitHub repo
Prompt: "Create a new folder and initialize a GitHub repo."

Note: The folder and repo were created successfully using the prompt. No issues encountered.
I did not have any issues with this promt. It created a file for promt notes and initialized a repo

## Step 2: Write Employee class with validation
Prompt: "Write a Python class called Employee with attributes: id, fname, lname, department, and phNumber. Use private variables and getters/setters. Add validation: - First/last names cannot be empty or contain digits - Department must be exactly 3 uppercase letters - Phone number must be 10 digits Include docstrings."

Note: Copilot successfully created the employee class using getters and setters. I did not have to change anything

## Step 3: Make ID read-only and format phone number
Prompt: "Update the Employee class so the employee ID is read-only after creation. Format phone numbers as (XXX)XXX-XXXX when accessed."

Note: Prompt accepted. Next, the Employee class will be updated to make the ID read-only after initialization and to format the phone number when accessed.

## Step 4: Load and save Employee objects from CSV
Prompt: "Write Python functions to load and save a list of Employee objects from a CSV file called employee_data.csv. The CSV columns should be id, fname, lname, department, phNumber. Expected outcome: - A function load_employees() returning a list of Employee objects. - A function save_employees() writing back to CSV."

Note: Functions load_employees and save_employees were created in employee_io.py. They read/write Employee objects to employee_data.csv as specified.

## Step 5: Add, edit, and delete Employee functions
Prompt: "Write Python functions that:\n- Add a new Employee to the list and save to CSV.\n- Edit an existing Employee (but do not allow changing ID).\n- Delete an Employee by index.\nInclude error handling.\nExpected outcome: - Functions create_employee, edit_employee, delete_employee that enforce rules. - Clear error messages when rules are broken."

Note: Functions create_employee, edit_employee, and delete_employee were added to employee_io.py. They enforce all rules, prevent ID changes. I needed to fix the error message when the rules were broken

## Step 6: Display employees in formatted output
Prompt: "Write a Python function that prints a list of employees in the format: 1. ID - Last, First - Department - Phone Expected outcome: - display_employees() prints neatly formatted output."

Note: The display_employees function was added to employee_io.py. It prints the list in the requested format and handles empty lists.

## Step 7: Menu-driven CLI main loop
Prompt: "Write a Python main loop that:\n- Loads employees from CSV at startup\n- Shows a menu with options: Add, Edit, Delete, List, Quit\n- Calls the right function based on input\n- Handles invalid input gracefully\nExpected outcome: - EmployeeApp.py with a menu-driven CLI program. - Business logic still lives in employee.py."

Note: EmployeeApp.py was created with a menu-driven CLI. It loads employees at startup, provides all menu options, and handles invalid input. All business logic remains in employee.py and employee_io.py.

## Step 8: Add test code and error logging
Prompt: "Add test code to Employee class that tries valid and invalid data. Log errors to a file called employee_test.log. Expected outcome: - Tests at the bottom of employee.py that create valid and invalid employees. - Errors logged to employee_test.log."

Note: Test code was added to the bottom of employee.py. It tries valid and invalid data, prints results, and logs errors to employee_test.log.
