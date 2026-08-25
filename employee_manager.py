import json
import os
from employee import Employee
from developer import Developer
from manager import Manager


class EmployeeManager:
    """
    Manages all employee operations (CRUD) and handles JSON file persistence.
    """
    def __init__(self, filename: str = "employees.json"):
        self.filename = filename
        self.employees = []
        self.load_from_json()

    def load_from_json(self) -> None:
        """
        Loads employee data from the JSON file and converts raw dictionaries
        into Employee, Developer, or Manager instances.
        """
        if not os.path.exists(self.filename):
            self.employees = []
            return

        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                data = json.load(file)
                self.employees = []
                for item in data:
                    emp_obj = self._create_employee_from_dict(item)
                    if emp_obj:
                        self.employees.append(emp_obj)
        except json.JSONDecodeError:
            print("Warning: JSON file format is invalid or corrupted. Starting with an empty employee list.")
            self.employees = []
            self.save_to_json()
        except Exception as e:
            print(f"Error loading file: {e}")
            self.employees = []

    def save_to_json(self) -> bool:
        """
        Converts all employee objects into dictionaries and saves them to the JSON file.
        """
        try:
            employee_dicts = [emp.to_dict() for emp in self.employees]
            with open(self.filename, "w", encoding="utf-8") as file:
                json.dump(employee_dicts, file, indent=4)
            return True
        except Exception as e:
            print(f"Error saving to JSON file: {e}")
            return False

    def _create_employee_from_dict(self, data: dict) -> Employee:
        """
        Helper method to instantiate the correct Employee child class based on role.
        """
        role = data.get("role", "Employee")
        emp_id = data.get("employee_id")
        name = data.get("name")
        dept = data.get("department")
        salary = data.get("salary")

        if role == "Developer":
            return Developer(emp_id, name, dept, salary)
        elif role == "Manager":
            return Manager(emp_id, name, dept, salary)
        else:
            return Employee(emp_id, name, dept, salary, role="Employee")

    def get_employee_by_id(self, employee_id: int):
        """
        Finds and returns an employee object by ID, or None if not found.
        """
        for emp in self.employees:
            if emp.employee_id == employee_id:
                return emp
        return None

    def add_employee(self, emp_id: int, name: str, department: str, role: str, salary: float) -> bool:
        """
        Adds a new employee if the ID is unique and auto-saves to JSON.
        """
        if self.get_employee_by_id(emp_id) is not None:
            print(f"\n[!] Error: Employee ID {emp_id} already exists! Duplicate IDs are not allowed.")
            return False

        if role == "Developer":
            new_emp = Developer(emp_id, name, department, salary)
        elif role == "Manager":
            new_emp = Manager(emp_id, name, department, salary)
        else:
            new_emp = Employee(emp_id, name, department, salary, role="Employee")

        self.employees.append(new_emp)
        self.save_to_json()
        print(f"\n[OK] Employee '{name}' added successfully as a {role}!")
        return True

    def view_all_employees(self) -> None:
        """
        Displays all employee details in a clean readable format.
        """
        if not self.employees:
            print("\n[!] No employee records found.")
            return

        print("\n" + "=" * 50)
        print("               EMPLOYEE DIRECTORY               ")
        print("=" * 50)
        for index, emp in enumerate(self.employees, start=1):
            print(f"Record #{index}:")
            emp.display_details()
            print("-" * 50)

    def search_by_id(self, emp_id: int) -> None:
        """
        Searches and displays employee details by employee ID.
        """
        emp = self.get_employee_by_id(emp_id)
        if emp:
            print("\n[OK] Employee Found:")
            print("-" * 40)
            emp.display_details()
            print("-" * 40)
        else:
            print(f"\n[!] No employee found with ID: {emp_id}")

    def search_by_name(self, name_query: str) -> None:
        """
        Searches and displays employee details matching name (case-insensitive).
        """
        results = [emp for emp in self.employees if name_query.lower() in emp.name.lower()]
        if results:
            print(f"\n[OK] Found {len(results)} matching record(s):")
            print("=" * 50)
            for emp in results:
                emp.display_details()
                print("-" * 50)
        else:
            print(f"\n[!] No employee found matching name: '{name_query}'")

    def update_employee(self, emp_id: int, new_name: str, new_dept: str, new_role: str, new_salary: float) -> bool:
        """
        Updates employee details for a given ID and auto-saves to JSON.
        """
        emp = self.get_employee_by_id(emp_id)
        if not emp:
            print(f"\n[!] Employee with ID {emp_id} not found.")
            return False

        # Re-instantiate if role changed to maintain correct polymorphic behavior
        self.employees.remove(emp)
        if new_role == "Developer":
            updated_emp = Developer(emp_id, new_name, new_dept, new_salary)
        elif new_role == "Manager":
            updated_emp = Manager(emp_id, new_name, new_dept, new_salary)
        else:
            updated_emp = Employee(emp_id, new_name, new_dept, new_salary, role="Employee")

        self.employees.append(updated_emp)
        self.save_to_json()
        print(f"\n[OK] Employee ID {emp_id} updated successfully!")
        return True

    def delete_employee(self, emp_id: int) -> bool:
        """
        Deletes an employee record after confirmation and auto-saves to JSON.
        """
        emp = self.get_employee_by_id(emp_id)
        if not emp:
            print(f"\n[!] Employee with ID {emp_id} not found.")
            return False

        print("\n[!] Employee record to be deleted:")
        emp.display_details()
        confirm = input("\nAre you sure you want to delete this record? (y/n): ").strip().lower()
        if confirm == 'y':
            self.employees.remove(emp)
            self.save_to_json()
            print(f"\n[OK] Employee ID {emp_id} deleted successfully.")
            return True
        else:
            print("\n[i] Delete operation cancelled.")
            return False

    def calculate_employee_bonus(self, emp_id: int) -> None:
        """
        Calculates and displays the bonus breakdown for a specific employee.
        Demonstrates polymorphism by invoking calculate_bonus() dynamically.
        """
        emp = self.get_employee_by_id(emp_id)
        if not emp:
            print(f"\n[!] Employee with ID {emp_id} not found.")
            return

        bonus_amount = emp.calculate_bonus()
        
        # Determine bonus percentage based on role
        if isinstance(emp, Developer):
            pct = "15%"
        elif isinstance(emp, Manager):
            pct = "20%"
        else:
            pct = "10%"

        print("\n" + "=" * 45)
        print("           BONUS CALCULATION REPORT          ")
        print("=" * 45)
        print(f"Employee ID      : {emp.employee_id}")
        print(f"Name             : {emp.name}")
        print(f"Role             : {emp.role}")
        print(f"Base Salary      : ${emp.salary:,.2f}")
        print(f"Bonus Percentage : {pct}")
        print(f"Bonus Amount     : ${bonus_amount:,.2f}")
        print(f"Total Package    : ${(emp.salary + bonus_amount):,.2f}")
        print("=" * 45)
