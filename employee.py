class Employee:
    """
    Base class representing a general Employee.
    Demonstrates encapsulation and default behavior for bonus calculation.
    """
    def __init__(self, employee_id: int, name: str, department: str, salary: float, role: str = "Employee"):
        self.employee_id = employee_id
        self.name = name
        self.department = department
        self.salary = salary
        self.role = role

    def calculate_bonus(self) -> float:
        """
        Base bonus calculation: 10% of base salary.
        """
        return self.salary * 0.10

    def display_details(self) -> None:
        """
        Displays employee details in a readable format.
        """
        print(f"ID         : {self.employee_id}")
        print(f"Name       : {self.name}")
        print(f"Department : {self.department}")
        print(f"Role       : {self.role}")
        print(f"Salary     : ${self.salary:,.2f}")

    def to_dict(self) -> dict:
        """
        Converts the Employee object into a dictionary for JSON serialization.
        """
        return {
            "employee_id": self.employee_id,
            "name": self.name,
            "department": self.department,
            "role": self.role,
            "salary": self.salary
        }
