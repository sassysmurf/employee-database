# Employee Database Management System

## Project Description

This project is a Python application that manages employee information using a relational SQLite database.

The application implements CRUD (Create, Read, Update, Delete) operations, allowing users to insert, retrieve, update and delete employee records.

The project uses Object-Oriented Programming (OOP) principles and separates employee data representation from database operations using an Employee entity class and an EmployeeDAO (Data Access Object) class.

## Technologies Used

- **Python** – Programming language.
- **SQLite** – Relational database management system.
- **DBeaver** – Database visualization and management.
- **Git and GitHub** – Version control and project hosting.

## Project Structure

```text
employee-database/
│
├── employee.py
├── employee_dao.py
├── main.py
├── employee_db.db
├── README.md
│
└── screenshots/
    ├── employee_table.png
    └── test_output.png
```

## Database Structure

The application uses an SQLite database named `employee_db.db`.

The database contains an `employee` table with the following columns:

| Column | Data Type | Description |
|---|---|---|
| id | INTEGER | Primary key with auto-increment |
| name | TEXT | Employee's full name |
| position | TEXT | Employee's job position |
| salary | REAL | Employee's salary |
| hire_date | TEXT | Employee's hiring date |

The database and employee table are automatically created when the application is initialized if they do not already exist.

### Database Screenshot

![Employee Database Table](screenshots/employee_table.png)

## Classes and Methods

### 1. Employee Class (`employee.py`)

The `Employee` class represents an employee and stores their personal and professional information.

It contains the following attributes:

- `id` – Unique employee identifier.
- `name` – Employee's name.
- `position` – Employee's job position.
- `salary` – Employee's salary.
- `hire_date` – Employee's hiring date.

The class uses private attributes and provides getters and setters to access and modify employee information.

**Methods:**

| Method | Description |
|---|---|
| `__init__()` | Initializes a new Employee object. |
| `get_id()` | Returns the employee's ID. |
| `get_name()` | Returns the employee's name. |
| `get_position()` | Returns the employee's position. |
| `get_salary()` | Returns the employee's salary. |
| `get_hire_date()` | Returns the employee's hire date. |
| `set_id()` | Updates the employee's ID. |
| `set_name()` | Updates the employee's name. |
| `set_position()` | Updates the employee's position. |
| `set_salary()` | Updates the employee's salary. |
| `set_hire_date()` | Updates the employee's hire date. |
| `__str__()` | Returns a readable representation of an Employee object. |

### 2. EmployeeDAO Class (`employee_dao.py`)

The `EmployeeDAO` class is responsible for communicating with the SQLite database.

It handles all database operations and separates database logic from the Employee entity class.

**Methods:**

| Method | Description |
|---|---|
| `__init__()` | Establishes the database connection and creates the employee table. |
| `create_table()` | Creates the employee table if it does not exist. |
| `insert(employee)` | Inserts a new employee into the database. |
| `get_by_id(id)` | Retrieves an employee using their ID. |
| `get_all()` | Retrieves all employees from the database. |
| `update(employee)` | Updates an existing employee's information. |
| `delete(id)` | Deletes an employee using their ID. |
| `close()` | Closes the database connection. |

## CRUD Operations

The application demonstrates all four CRUD operations:

### 1. Create

Creates a new Employee object and inserts it into the database using the `insert()` method.

### 2. Read

Retrieves employee information using:

- `get_by_id(id)` – Retrieves a specific employee.
- `get_all()` – Retrieves all employees.

### 3. Update

Modifies an employee's information using setters and saves the changes with the `update()` method.

### 4. Delete

Removes an employee from the database using the `delete(id)` method.

## How to Run the Application

### Prerequisites

- Python 3 installed.
- An IDE or code editor, such as PyCharm or VS Code.

SQLite is included in Python's standard library, so no additional database package installation is required.

### Installation and Execution

1. Clone the repository:

```bash
git clone https://github.com/sassysmurf/employee-database.git
```

2. Navigate to the project directory:

```bash
cd employee-database
```

3. Run the application:

```bash
python main.py
```

The application automatically creates the SQLite database and employee table if they do not already exist.

It then executes the CRUD operations and displays the results in the console.

## Sample Input and Output

### Sample Input

The application creates an employee with the following information:

```text
Name: John Smith
Position: Software Developer
Salary: 45000.0
Hire date: 2024-01-15
```

The employee's information is then updated:

```text
Name: John Brown
Position: Senior Developer
Salary: 55000.0
```

### Sample Output

```text
--- CREATE EMPLOYEE ---
Employee inserted successfully!
Generated ID: 6

--- GET EMPLOYEE BY ID ---
ID: 6, Name: John Smith, Position: Software Developer, Salary: 45000.0, Hire date: 2024-01-15

--- GET ALL EMPLOYEES ---
ID: 1, Name: John Smith, Position: Developer, Salary: 45000.0, Hire date: 2023-01-15
ID: 2, Name: Sarah Johnson, Position: Manager, Salary: 55000.0, Hire date: 2022-05-10
ID: 3, Name: David Brown, Position: Designer, Salary: 40000.0, Hire date: 2024-02-20
ID: 4, Name: John Smith, Position: Software Developer, Salary: 45000.0, Hire date: 2024-01-15
ID: 6, Name: John Smith, Position: Software Developer, Salary: 45000.0, Hire date: 2024-01-15

--- UPDATE EMPLOYEE ---
Rows updated: 1
ID: 6, Name: John Brown, Position: Senior Developer, Salary: 55000.0, Hire date: 2024-01-15

--- DELETE EMPLOYEE ---
Rows deleted: 1

--- VERIFY DELETION ---
Employee successfully deleted!
```

*Note: The generated employee ID and the GET ALL output may differ depending on the existing database records.*

### Test Output Screenshot

![CRUD Operations Test Output](screenshots/test_output.png)

## Author

sassysmurf

## License

This project was created for educational purposes as part of a Python and database programming assignment.