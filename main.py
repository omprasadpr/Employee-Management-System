import sys
from employee_manager import EmployeeManager


def display_menu():
    print("\n" + "=" * 45)
    print("      EMPLOYEE MANAGEMENT SYSTEM (OOP)      ")
    print("=" * 45)
    print("  1. Add Employee")
    print("  2. View All Employees")
    print("  3. Search Employee")
    print("  4. Update Employee")
    print("  5. Delete Employee")
    print("  6. Calculate Employee Bonus")
    print("  7. Save Data")
    print("  8. Exit")
    print("=" * 45)


def get_positive_int(prompt: str) -> int:
    while True:
        try:
            val = int(input(prompt).strip())
            if val <= 0:
                print("[!] Input must be a positive integer. Please try again.")
                continue
            return val
        except ValueError:
            print("[!] Invalid input. Please enter a valid numeric integer.")


def get_positive_float(prompt: str) -> float:
    while True:
        try:
            val = float(input(prompt).strip())
            if val <= 0:
                print("[!] Salary must be a positive number. Please try again.")
                continue
            return val
        except ValueError:
            print("[!] Invalid input. Please enter a valid decimal number.")


def get_role_choice() -> str:
    print("\nSelect Role:")
    print("  1. Employee (10% Bonus)")
    print("  2. Developer (15% Bonus)")
    print("  3. Manager (20% Bonus)")
    while True:
        choice = input("Enter role choice (1-3): ").strip()
        if choice == "1":
            return "Employee"
        elif choice == "2":
            return "Developer"
        elif choice == "3":
            return "Manager"
        else:
            print("[!] Invalid selection. Please enter 1, 2, or 3.")


def main():
    manager = EmployeeManager("employees.json")

    while True:
        display_menu()
        choice = input("Select an option (1-8): ").strip()

        if choice == "1":
            print("\n--- Add New Employee ---")
            emp_id = get_positive_int("Enter Employee ID: ")
            
            # Check duplicate ID early
            if manager.get_employee_by_id(emp_id):
                print(f"\n[!] Error: Employee with ID {emp_id} already exists!")
                continue

            name = input("Enter Employee Name: ").strip()
            while not name:
                print("[!] Name cannot be empty.")
                name = input("Enter Employee Name: ").strip()

            department = input("Enter Department: ").strip()
            while not department:
                print("[!] Department cannot be empty.")
                department = input("Enter Department: ").strip()

            role = get_role_choice()
            salary = get_positive_float("Enter Salary ($): ")

            manager.add_employee(emp_id, name, department, role, salary)

        elif choice == "2":
            manager.view_all_employees()

        elif choice == "3":
            print("\n--- Search Employee ---")
            print("1. Search by Employee ID")
            print("2. Search by Employee Name")
            sub_choice = input("Choose search method (1-2): ").strip()

            if sub_choice == "1":
                emp_id = get_positive_int("Enter Employee ID to search: ")
                manager.search_by_id(emp_id)
            elif sub_choice == "2":
                name_query = input("Enter Employee Name (or partial name): ").strip()
                if name_query:
                    manager.search_by_name(name_query)
                else:
                    print("[!] Search query cannot be empty.")
            else:
                print("[!] Invalid search choice.")

        elif choice == "4":
            print("\n--- Update Employee ---")
            emp_id = get_positive_int("Enter Employee ID to update: ")
            emp = manager.get_employee_by_id(emp_id)
            if not emp:
                print(f"\n[!] Employee with ID {emp_id} not found.")
                continue

            print(f"\nUpdating details for Employee ID: {emp_id}")
            print(f"Current Name: {emp.name}")
            new_name = input("Enter New Name (leave blank to keep current): ").strip()
            if not new_name:
                new_name = emp.name

            print(f"Current Department: {emp.department}")
            new_dept = input("Enter New Department (leave blank to keep current): ").strip()
            if not new_dept:
                new_dept = emp.department

            print(f"Current Role: {emp.role}")
            change_role = input("Do you want to change the Role? (y/n): ").strip().lower()
            if change_role == 'y':
                new_role = get_role_choice()
            else:
                new_role = emp.role

            print(f"Current Salary: ${emp.salary:,.2f}")
            change_sal = input("Do you want to change the Salary? (y/n): ").strip().lower()
            if change_sal == 'y':
                new_salary = get_positive_float("Enter New Salary ($): ")
            else:
                new_salary = emp.salary

            manager.update_employee(emp_id, new_name, new_dept, new_role, new_salary)

        elif choice == "5":
            print("\n--- Delete Employee ---")
            emp_id = get_positive_int("Enter Employee ID to delete: ")
            manager.delete_employee(emp_id)

        elif choice == "6":
            print("\n--- Calculate Employee Bonus ---")
            emp_id = get_positive_int("Enter Employee ID: ")
            manager.calculate_employee_bonus(emp_id)

        elif choice == "7":
            if manager.save_to_json():
                print(f"\n[OK] Data successfully saved to '{manager.filename}'.")
            else:
                print("\n[!] Failed to save data.")

        elif choice == "8":
            manager.save_to_json()
            print("\nThank you for using Employee Management System. Goodbye!")
            sys.exit(0)

        else:
            print("\n[!] Invalid menu choice. Please select a number between 1 and 8.")


if __name__ == "__main__":
    main()
