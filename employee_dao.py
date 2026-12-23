import sqlite3
from employee import Employee

class EmployeeDAO:
    """
    Data Access Object (DAO) responsible for managing employee records.

    This class handles all database operations (CRUD):
    - Create: Insert new employees.
    - Read: Retrieve employees by ID or retrieve all employees.
    - Update: Modify existing employee records.
    - Delete: Remove employees from the database.
    """

    def __init__(self, databasename):
        """
        Initializes the database connection.

        Parameters:
            databasename (str): Name or path of the SQLite database file.

        Establishes a connection to the database and creates
        a cursor for executing SQL statements.
        """
        self.__conn = sqlite3.connect(databasename)
        self.__cursor = self.__conn.cursor()

        # Create the employee table if it doesn't already exist
        self.create_table()


    def create_table(self):
        """
        Creates the employee table in the database.

        The table contains:
            id: Primary key with automatic increment.
            name: Employee's name.
            position: Employee's job position.
            salary: Employee's salary.
            hire_date: Employee's hiring date.

        IF NOT EXISTS prevents an error if the table already exists.
        """

        sql = '''
            CREATE TABLE IF NOT EXISTS employee (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                position TEXT NOT NULL,
                salary REAL NOT NULL,
                hire_date TEXT NOT NULL
            )
        '''

        self.__cursor.execute(sql)
        self.__conn.commit()


    def get_all(self):
        """
        Retrieves all employees from the employee table.

        Returns:
            list: A list of Employee objects.
                  Returns an empty list if no employees exist.
        """

        sql = 'SELECT * FROM employee'
        self.__cursor.execute(sql)

        rows = self.__cursor.fetchall()

        # Store all retrieved employees in a list
        employees = []

        # Convert each database row into an Employee object
        for row in rows:
            e = Employee(
                id=row[0],
                name=row[1],
                position=row[2],
                salary=row[3],
                hire_date=row[4]
            )

            employees.append(e)

        return employees


    def get_by_id(self, id ):
        """
        Retrieves an employee from the database using their ID.

        Parameters:
            id (int): ID of the employee to retrieve.

        Returns:
            Employee: Employee object if found, otherwise None.
        """

        sql = '''
            SELECT id, name, position, salary, hire_date
            FROM employee
            WHERE id = ?
        '''

        self.__cursor.execute(sql, (id,))
        row = self.__cursor.fetchone()

        # Convert the database row into an Employee object
        if row:
            employee = Employee(
                id=row[0],
                name=row[1],
                position=row[2],
                salary=row[3],
                hire_date=row[4])
        else:
            employee = None

        return employee


    def insert(self, employee: Employee):
        """
        Inserts a new employee into the employee table.

        Parameters:
            employee (Employee): Employee object containing the data.

        Returns:
            int: The ID automatically assigned to the new employee.
        """

        sql = '''
            INSERT INTO employee(name, position, salary, hire_date)
            VALUES(?, ?, ?, ?)
        '''

        # Execute INSERT using parameterized SQL
        self.__cursor.execute(sql, (
            employee.get_name(),
            employee.get_position(),
            employee.get_salary(),
            employee.get_hire_date()
        ))

        # Save changes to the database
        self.__conn.commit()

        # Return the ID of the newly inserted employee
        return self.__cursor.lastrowid


    def update(self, employee: Employee):
        """
        Updates an existing employee's information in the database.

        Parameters:
            employee (Employee): Employee object containing updated data.

        Returns:
            int: Number of rows affected by the UPDATE operation.
        """

        sql = '''
            UPDATE employee
            SET name = ?, position = ?, salary = ?, hire_date = ?
            WHERE id = ?
        '''

        self.__cursor.execute(sql, (
            employee.get_name(),
            employee.get_position(),
            employee.get_salary(),
            employee.get_hire_date(),
            employee.get_id()
        ))

        # Save the updated employee information
        self.__conn.commit()

        return self.__cursor.rowcount


    def delete(self, id: int):
        """
        Deletes an employee from the database using their ID.

        Parameters:
            id (int): ID of the employee to delete.

        Returns:
            int: Number of rows deleted (0 if employee was not found).
        """

        sql = '''
            DELETE FROM employee
            WHERE id = ?
        '''

        self.__cursor.execute(sql, (id,))
        self.__conn.commit()

        return self.__cursor.rowcount


    def close(self):
        """
        Closes the database connection.

        Should be called when database operations are finished.
        """
        self.__conn.close()