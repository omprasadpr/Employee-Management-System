from employee import Employee


class Developer(Employee):
    """
    Developer child class inheriting from Employee.
    Demonstrates inheritance and method overriding for bonus calculation.
    """
    def __init__(self, employee_id: int, name: str, department: str, salary: float):
        super().__init__(employee_id, name, department, salary, role="Developer")

    def calculate_bonus(self) -> float:
        """
        Overridden bonus calculation for Developer: 15% of base salary.
        """
        return self.salary * 0.15
