from database import connect, create_table

create_table()

def add_employee():
    conn = connect()
    cursor = conn.cursor()

    emp_id = input("Enter ID: ")
    name = input("Enter Name: ")
    email = input("Enter Email: ")
    dept = input("Enter Department: ")
    salary = input("Enter Salary: ")

    try:
        cursor.execute("INSERT INTO employees VALUES (?, ?, ?, ?, ?)",
                       (emp_id, name, email, dept, salary))
        conn.commit()
        print("Employee added!")
    except:
        print("Error! Maybe duplicate ID or email.")

    conn.close()


def view_employees():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM employees")
    rows = cursor.fetchall()

    for row in rows:
        print(row)

    conn.close()


def search_employee():
    emp_id = input("Enter ID to search: ")

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM employees WHERE emp_id=?", (emp_id,))
    row = cursor.fetchone()

    if row:
        print(row)
    else:
        print("Not found!")

    conn.close()


def delete_employee():
    emp_id = input("Enter ID to delete: ")

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM employees WHERE emp_id=?", (emp_id,))
    conn.commit()

    print("Deleted!")
    conn.close()


while True:
    print("\n1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Delete Employee")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_employee()
    elif choice == "2":
        view_employees()
    elif choice == "3":
        search_employee()
    elif choice == "4":
        delete_employee()
    elif choice == "5":
        break
    else:
        print("Invalid choice!")