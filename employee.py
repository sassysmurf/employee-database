class Employee:
    """
    Represents an employee in the employee database.

    Each employee has an ID, name, position, salary and hire date.
    Private attributes are accessed and modified through getters
    and setters.
    """

    def __init__(self, id, name, position, salary, hire_date):
        """
        Initializes a new Employee object.

        Parameters:
            id (int): Employee's unique database ID.
            name (str): Employee's full name.
            position (str): Employee's job position.
            salary (float): Employee's salary.
            hire_date (str): Employee's hiring date.
        """
        # Initialize private employee attributes
        self.__id = id
        self.__name = name
        self.__position = position
        self.__salary = salary
        self.__hire_date = hire_date

    # ---------------- GETTERS ----------------
    # Getters return the values of private attributes.
    def get_id(self):
        """Returns the employee's ID."""
        return self.__id

    def get_name(self):
        """Returns the employee's name."""
        return self.__name

    def get_position(self):
        """Returns the employee's job position."""
        return self.__position

    def get_salary(self):
        """Returns the employee's salary."""
        return self.__salary

    def get_hire_date(self):
        """Returns the employee's hire date."""
        return self.__hire_date

    # ---------------- SETTERS ----------------
    # Setters allow us to modify private attributes.

    def set_id(self, id):
        """Updates the employee's ID."""
        self.__id = id

    def set_name(self, name):
        """Updates the employee's name."""
        self.__name = name

    def set_position(self, position):
        """Updates the employee's job position."""
        self.__position = position

    def set_salary(self, salary):
        """Updates the employee's salary."""
        self.__salary = salary

    def set_hire_date(self, hire_date):
        """Updates the employee's hire date."""
        self.__hire_date = hire_date


    # ---------------- STRING REPRESENTATION ----------------
    def __str__(self):
        """
        Returns a readable string representation of an Employee object.

        This method is automatically called when print() is used
        with an Employee object.
        """
        return (
            f'ID: {self.__id}, '
            f'Name: {self.__name}, '
            f'Position: {self.__position}, '
            f'Salary: {self.__salary}, '
            f'Hire date: {self.__hire_date}'
        )
