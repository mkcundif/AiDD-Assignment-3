"""
Employee class definition with validation and encapsulation.
"""

import re

class Employee:
    """
    Represents an employee with validated attributes.
    
    Attributes:
        id (int): Employee ID
        fname (str): First name (non-empty, no digits)
        lname (str): Last name (non-empty, no digits)
        department (str): Department (3 uppercase letters)
        phNumber (str): Phone number (10 digits)
    """
    def __init__(self, id, fname, lname, department, phNumber):
        self._id = id  # Set directly to make read-only
        self.fname = fname
        self.lname = lname
        self.department = department
        self.phNumber = phNumber

    @property
    def id(self):
        """
        Get employee ID. Read-only after creation.
        """
        return self._id

    @property
    def fname(self):
        """Get first name."""
        return self._fname

    @fname.setter
    def fname(self, value):
        if not value or any(char.isdigit() for char in value):
            raise ValueError("First name cannot be empty or contain digits.")
        self._fname = value

    @property
    def lname(self):
        """Get last name."""
        return self._lname

    @lname.setter
    def lname(self, value):
        if not value or any(char.isdigit() for char in value):
            raise ValueError("Last name cannot be empty or contain digits.")
        self._lname = value

    @property
    def department(self):
        """Get department."""
        return self._department

    @department.setter
    def department(self, value):
        if not re.fullmatch(r"[A-Z]{3}", value):
            raise ValueError("Department must be exactly 3 uppercase letters.")
        self._department = value

    @property
    def phNumber(self):
        """
        Get phone number formatted as (XXX)XXX-XXXX.
        """
        raw = self._phNumber
        return f"({raw[:3]}){raw[3:6]}-{raw[6:]}"


    @phNumber.setter
    def phNumber(self, value):
        if not re.fullmatch(r"\d{10}", value):
            raise ValueError("Phone number must be exactly 10 digits.")
        self._phNumber = value


# --- Test code for Employee class ---
if __name__ == "__main__":
    import logging
    logging.basicConfig(filename="employee_test.log", level=logging.ERROR, filemode='w')

    test_cases = [
        # Valid
        {"id": 1, "fname": "Alice", "lname": "Smith", "department": "HRD", "phNumber": "1234567890"},
        # Invalid first name (empty)
        {"id": 2, "fname": "", "lname": "Jones", "department": "ENG", "phNumber": "1234567890"},
        # Invalid last name (digit)
        {"id": 3, "fname": "Bob", "lname": "Lee2", "department": "ENG", "phNumber": "1234567890"},
        # Invalid department (not 3 uppercase)
        {"id": 4, "fname": "Carol", "lname": "White", "department": "eng", "phNumber": "1234567890"},
        # Invalid phone (not 10 digits)
        {"id": 5, "fname": "Dan", "lname": "Brown", "department": "MKT", "phNumber": "12345"},
    ]

    for i, data in enumerate(test_cases, 1):
        try:
            emp = Employee(**data)
            print(f"Test {i}: Created Employee {emp.id} - {emp.lname}, {emp.fname} - {emp.department} - {emp.phNumber}")
        except Exception as e:
            print(f"Test {i}: Error - {e}")
            logging.error(f"Test {i}: {e} | Data: {data}")
