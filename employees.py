# employee.py

import database

def getAll():
    _, cursor = database.connect()
    cursor.execute("SELECT * FROM employees")
    return cursor.fetchall()

def getEmployee():
    _, cursor = database.connect()
    cursor.execute("SELECT id FROM employees LIMIT 1")
    return cursor.fetchone()

def insert(employee_data):
    connection, cursor = database.connect()
    print("SHOW ME THE DATA!")
    print(employee_data["first_name"])
    cursor.execute(
        "INSERT INTO employees "
        "(first_name, last_name, email, age) " \
        "VALUES (%s, %s, %s, %s)"
        "RETURNING *", 
        [
          employee_data["first_name"], 
          employee_data["last_name"], 
          employee_data["email"], 
          employee_data["age"]
          # employee_data["company_id"]
        ]
    )
    new_record = cursor.fetchone()
    return new_record

def update(employee_id, age):
    connection, cursor = database.connect()
    cursor.execute(
        "UPDATE employees " \
        "SET age=%s " \
        "WHERE id = %s", [age, employee_id]
    )
    connection.commit()

def delete(employee_id):
    connection, cursor = database.connect()
    cursor.execute(
        "DELETE FROM employees " \
        "WHERE id = %s", [employee_id]
    )
    connection.commit()