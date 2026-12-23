from employee import Employee
from employee_dao import EmployeeDAO


def main():
    """
    Main function used to test the Employee database application.

    Creates an EmployeeDAO object and tests all CRUD operations:
    1. Create - Insert a new employee.
    2. Read - Retrieve an employee by ID.
    3. Read - Retrieve all employees.
    4. Update - Modify an employee's information.
    5. Delete - Remove an employee from the database.
    """

    # Initialize the database connection and create the employee table
    dao = EmployeeDAO("employee_db.db")

    try:

        # ---------------- CREATE ----------------
        # Create a new Employee object with initial information

        print("\n--- CREATE EMPLOYEE ---")

        employee = Employee(
            None,
            "John Smith",
            "Software Developer",
            45000.0,
            "2024-01-15"
        )

        # Insert the employee into the database
        # Store the automatically generated employee ID
        employee_id = dao.insert(employee)

        print("Employee inserted successfully!")
        print("Generated ID:", employee_id)


        # ---------------- READ BY ID ----------------
        # Retrieve the employee using the generated ID

        print("\n--- GET EMPLOYEE BY ID ---")

        employee = dao.get_by_id(employee_id)

        if employee:
            print(employee)


        # ---------------- READ ALL ----------------
        # Retrieve all employees currently stored in the database

        print("\n--- GET ALL EMPLOYEES ---")

        employees = dao.get_all()

        # Display each employee from the returned list
        for e in employees:
            print(e)


        # ---------------- UPDATE ----------------
        # Modify the employee's information using setters

        print("\n--- UPDATE EMPLOYEE ---")

        employee.set_name("John Brown")
        employee.set_position("Senior Developer")
        employee.set_salary(55000.0)

        # Save the updated employee information in the database
        updated = dao.update(employee)

        print("Rows updated:", updated)

        # Retrieve the employee again to verify the changes
        updated_employee = dao.get_by_id(employee_id)
        print(updated_employee)


        # ---------------- DELETE ----------------
        # Delete the employee from the database using their ID

        print("\n--- DELETE EMPLOYEE ---")

        deleted = dao.delete(employee_id)

        print("Rows deleted:", deleted)


        # ---------------- VERIFY DELETION ----------------
        # Check whether the employee still exists in the database

        print("\n--- VERIFY DELETION ---")

        employee = dao.get_by_id(employee_id)

        if employee is None:
            print("Employee successfully deleted!")
        else:
            print("Employee still exists in the database.")


    finally:
        # Always close the database connection when finished
        dao.close()


# Execute main() only when this file is run directly
if __name__ == '__main__':
    main()
