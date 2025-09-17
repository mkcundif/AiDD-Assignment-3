from employee_io import load_employees, save_employees, create_employee, edit_employee, delete_employee, display_employees


def main():
    employees = []
    try:
        employees = load_employees()
    except FileNotFoundError:
        print("No employee_data.csv found. Starting with an empty list.")
    except Exception as e:
        print(f"Error loading employees: {e}")

    while True:
        print("\nEmployee Management Menu:")
        print("1. List Employees")
        print("2. Add Employee")
        print("3. Edit Employee")
        print("4. Delete Employee")
        print("5. Quit")
        choice = input("Select an option (1-5): ").strip()

        if choice == '1':
            display_employees(employees)
        elif choice == '2':
            try:
                id = int(input("Enter ID: "))
                fname = input("Enter first name: ").strip()
                lname = input("Enter last name: ").strip()
                department = input("Enter department (3 uppercase letters): ").strip()
                phNumber = input("Enter phone number (10 digits): ").strip()
                success, msg = create_employee(employees, id, fname, lname, department, phNumber)
                if success:
                    print("Employee added.")
                else:
                    print(f"Error: {msg}")
            except Exception as e:
                print(f"Error: {e}")
        elif choice == '3':
            try:
                display_employees(employees)
                idx = int(input("Enter employee number to edit: ")) - 1
                fname = input("Enter new first name (leave blank to keep): ").strip()
                lname = input("Enter new last name (leave blank to keep): ").strip()
                department = input("Enter new department (leave blank to keep): ").strip()
                phNumber = input("Enter new phone number (leave blank to keep): ").strip()
                kwargs = {}
                if fname: kwargs['fname'] = fname
                if lname: kwargs['lname'] = lname
                if department: kwargs['department'] = department
                if phNumber: kwargs['phNumber'] = phNumber
                success, msg = edit_employee(employees, idx, **kwargs)
                if success:
                    print("Employee updated.")
                else:
                    print(f"Error: {msg}")
            except Exception as e:
                print(f"Error: {e}")
        elif choice == '4':
            try:
                display_employees(employees)
                idx = int(input("Enter employee number to delete: ")) - 1
                confirm = input("Are you sure? (y/n): ").strip().lower()
                if confirm == 'y':
                    success, msg = delete_employee(employees, idx)
                    if success:
                        print("Employee deleted.")
                    else:
                        print(f"Error: {msg}")
                else:
                    print("Delete cancelled.")
            except Exception as e:
                print(f"Error: {e}")
        elif choice == '5':
            print("Saving and exiting...")
            save_employees(employees)
            break
        else:
            print("Invalid option. Please enter a number from 1 to 5.")

if __name__ == "__main__":
    main()
