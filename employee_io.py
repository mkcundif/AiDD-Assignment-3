import csv
from employee import Employee

def load_employees(filename="employee_data.csv"):
    """
    Load employees from a CSV file and return a list of Employee objects.
    """
    employees = []
    with open(filename, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            emp = Employee(
                int(row['id']),
                row['fname'],
                row['lname'],
                row['department'],
                row['phNumber'] if 'phNumber' in row else row['phnumber']
            )
            employees.append(emp)
    return employees

def save_employees(employees, filename="employee_data.csv"):
    """
    Save a list of Employee objects to a CSV file.
    """
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['id', 'fname', 'lname', 'department', 'phNumber']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for emp in employees:
            writer.writerow({
                'id': emp.id,
                'fname': emp.fname,
                'lname': emp.lname,
                'department': emp.department,
                'phNumber': emp._phNumber  # store as digits
            })


def create_employee(employees, id, fname, lname, department, phNumber, filename="employee_data.csv"):
    """
    Add a new Employee to the list and save to CSV. Returns (True, None) on success, (False, error_message) on failure.
    """
    try:
        # Check for duplicate ID
        if any(emp.id == id for emp in employees):
            return False, f"Employee with ID {id} already exists."
        emp = Employee(id, fname, lname, department, phNumber)
        employees.append(emp)
        save_employees(employees, filename)
        return True, None
    except Exception as e:
        return False, str(e)


def edit_employee(employees, index, fname=None, lname=None, department=None, phNumber=None, filename="employee_data.csv"):
    """
    Edit an existing Employee (except ID). Returns (True, None) on success, (False, error_message) on failure.
    """
    try:
        if index < 0 or index >= len(employees):
            return False, f"No employee at index {index}."
        emp = employees[index]
        if fname is not None:
            emp.fname = fname
        if lname is not None:
            emp.lname = lname
        if department is not None:
            emp.department = department
        if phNumber is not None:
            emp.phNumber = phNumber
        save_employees(employees, filename)
        return True, None
    except Exception as e:
        return False, str(e)


def delete_employee(employees, index, filename="employee_data.csv"):
    """
    Delete an Employee by index. Returns (True, None) on success, (False, error_message) on failure.
    """
    try:
        if index < 0 or index >= len(employees):
            return False, f"No employee at index {index}."
        del employees[index]
        save_employees(employees, filename)
        return True, None
    except Exception as e:
        return False, str(e)


def display_employees(employees):
    """
    Print a list of employees in the format:
    1. ID - Last, First - Department - Phone
    """
    if not employees:
        print("No employees to display.")
        return
    for idx, emp in enumerate(employees, 1):
        print(f"{idx}. {emp.id} - {emp.lname}, {emp.fname} - {emp.department} - {emp.phNumber}")
