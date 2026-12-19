import mysql.connector
import os

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.environ.get("DB_PASSWORD",""),
        database="ems",
        use_pure=True
    )

def view_employees():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT e.emp_id, e.name, d.dept_name, e.salary
        FROM employees e
        JOIN departments d ON e.dept_id = d.dept_id
    """)
    for row in cursor.fetchall():
        print(row)
    cursor.close()
    conn.close()
def add_employee(name, email, phone, dept_id, salary, join_date):
    conn = get_connection()
    cursor = conn.cursor()
    query = """INSERT INTO employees
               (name, email, phone, dept_id, salary, join_date)
               VALUES (%s, %s, %s, %s, %s, %s)"""
    cursor.execute(query, (name, email, phone, dept_id, salary, join_date))
    conn.commit()
    cursor.close()
    conn.close()
    print("Employee added!")

def delete_employee(emp_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM employees WHERE emp_id = %s", (emp_id,))
    conn.commit()
    cursor.close()
    conn.close()
    print("Employee deleted!")
def update_salary(emp_id, new_salary):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE employees SET salary = %s WHERE emp_id = %s",
        (new_salary, emp_id)
    )
    conn.commit()
    cursor.close()
    conn.close()
    print("Salary updated!")

def search_employee(name):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT emp_id, name, email, salary FROM employees WHERE name LIKE %s",
        ("%" + name + "%",)
    )
    for row in cursor.fetchall():
        print(row)
    cursor.close()
    conn.close()
def menu():
    while True:
        print("\n--- Employee Management System ---")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Update Salary")
        print("4. Delete Employee")
        print("5. Search Employee")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Name: ")
            email = input("Email: ")
            phone = input("Phone: ")
            dept_id = int(input("Dept ID (1-HR, 2-IT, 3-Finance, 4-Sales): "))
            salary = float(input("Salary: "))
            join_date = input("Join date (YYYY-MM-DD): ")
            add_employee(name, email, phone, dept_id, salary, join_date)
        elif choice == "2":
            view_employees()
        elif choice == "3":
            emp_id = int(input("Employee ID: "))
            new_salary = float(input("New salary: "))
            update_salary(emp_id, new_salary)
        elif choice == "4":
            emp_id = int(input("Employee ID: "))
            delete_employee(emp_id)
        elif choice == "5":
            name = input("Name to search: ")
            search_employee(name)
        elif choice == "6":
            print("Bye!")
            break
        else:
            print("Invalid choice, try again")

menu()