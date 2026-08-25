# Employee Management System (Python OOP)

A clean, beginner-friendly console-based Employee Management System built in Python using Object-Oriented Programming (OOP) principles and JSON file storage. Designed specifically for fresher software engineers to showcase clean code, polymorphism, inheritance, and data persistence in interviews.

---

## 📌 Features

1. **Add Employee**: Create new records with unique IDs and roles (`Employee`, `Developer`, or `Manager`).
2. **View All Employees**: Display all employee details in a structured format.
3. **Search Employee**: Search by unique Employee ID or partial Name.
4. **Update Employee**: Modify name, department, role, or salary while maintaining ID integrity.
5. **Delete Employee**: Safely remove records with interactive deletion confirmation.
6. **Calculate Employee Bonus**: Polymorphic bonus calculation based on employee role:
   - Base `Employee`: 10% bonus
   - `Developer`: 15% bonus
   - `Manager`: 20% bonus
7. **JSON Persistence**: Auto-saves and reloads records automatically to/from `employees.json`.
8. **Robust Error Handling**: Exception handling for invalid IDs, salaries, choices, and JSON formatting.

---

## 🧩 OOP Concepts Used

- **Encapsulation**: Attributes (`employee_id`, `name`, `department`, `salary`, `role`) and behavior (`display_details()`, `calculate_bonus()`, `to_dict()`) are grouped together inside classes.
- **Inheritance**: `Developer` and `Manager` child classes inherit attributes and base methods from the parent `Employee` class using `super().__init__()`.
- **Method Overriding**: `calculate_bonus()` is overridden in `Developer` and `Manager` to compute role-specific bonus percentages.
- **Polymorphism**: The `EmployeeManager` calls `emp.calculate_bonus()` uniformly on any employee object without needing explicit conditional checks—Python dynamically resolves the correct method based on object type at runtime.

---

## 🛠️ Tech Stack

- **Language**: Python 3.x (Standard Library only)
- **Persistence**: Built-in `json` module
- **User Interface**: Command Line Interface (CLI)

---

## 📁 Project Structure

```text
EmployeeManagementSystem/
│
├── main.py                # Application entry point & interactive CLI menu
├── employee.py            # Base Employee class (10% bonus)
├── developer.py           # Developer subclass overriding calculate_bonus() (15%)
├── manager.py             # Manager subclass overriding calculate_bonus() (20%)
├── employee_manager.py    # Operations logic (CRUD) & JSON persistence
├── employees.json         # JSON file storing serialized employee data
└── README.md              # Project documentation & interview guide
```

---

## 🚀 How to Run the Project

1. Open your terminal / command prompt.
2. Navigate to the project directory:
   ```bash
   cd EmployeeManagementSystem
   ```
3. Run the application:
   ```bash
   python main.py
   ```

---

## 💾 How JSON Persistence Works

Because JSON cannot natively serialize custom Python objects directly:
1. **Saving (`json.dump`)**:
   - `to_dict()` converts each `Employee`, `Developer`, or `Manager` instance into a standard Python `dict`.
   - `open("employees.json", "w")` opens the file.
   - `json.dump(employee_dicts, file, indent=4)` writes the list of dictionaries to `employees.json`.

2. **Loading (`json.load`)**:
   - `open("employees.json", "r")` reads the file.
   - `json.load(file)` parses the JSON text back into a list of Python dictionaries.
   - `_create_employee_from_dict()` inspects the `"role"` key in each dictionary and instantiates the matching class (`Developer`, `Manager`, or `Employee`).

---

## 💡 Interview Explanation (For Freshers)

> **How to explain this project in 60 seconds:**
>
> "I built a console-based Employee Management System in Python to demonstrate core Object-Oriented Programming (OOP) concepts and file handling without relying on external frameworks.
>
> The project follows a modular structure:
> 1. An **`Employee` base class** contains shared attributes like ID, name, department, salary, and a default `calculate_bonus()` method returning 10%.
> 2. **`Developer` and `Manager` child classes** inherit from `Employee` and **override** `calculate_bonus()` to return 15% and 20% respectively, demonstrating **polymorphism**.
> 3. An **`EmployeeManager` class** handles all CRUD operations and data persistence using Python's `json` module.
> 4. To handle persistence cleanly, I convert objects to dictionaries when saving with `json.dump()`, and instantiate the correct subclass based on the saved `"role"` attribute when loading with `json.load()`.
> 5. Input validation and `try-except` blocks ensure the CLI application is resilient to invalid user inputs."
