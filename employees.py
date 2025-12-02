# I used Claude's help to separate the connection 
# logic from the queries in this page.

import database

def get_all():
  # Explanation for: 
  #     _, cursor = database.connect()
  # Calls the connect() function from the 
  # database module, which returns two values: 
  # (connection, cursor). We use _ to ignore 
  # the connection since we don't need it here, 
  # and assign the cursor to the variable cursor. 
  # This gives us the cursor object to execute queries.
  _, cursor = database.connect()
  cursor.execute("SELECT * FROM employees")
  return cursor.fetchall()

def get_employee(employee_id):
  _, cursor = database.connect()
  cursor.execute(
    "SELECT * FROM employees " \
    "WHERE id = %s", [employee_id]
  )
  return cursor.fetchone()

def insert(employee_data):
  # Explanation for: 
  #     connection, cursor = database.connect()
  # Calls database.connect() and this time we 
  # capture both the connection and cursor. We 
  # need the connection object here because we'll 
  # need to call .commit() on it later.
  connection, cursor = database.connect()
  cursor.execute(
    "INSERT INTO employees "
    "(first_name, last_name, age, email, company_id) " \
    "VALUES (%s, %s, %s, %s, %s )"
    "RETURNING *", 
    [
      employee_data["first_name"], 
      employee_data["last_name"], 
      employee_data["age"],
      employee_data["email"],
      employee_data["company_id"]
    ]
  )
  new_record = cursor.fetchone()
  connection.commit()
  return new_record

def update(employee_data):
  connection, cursor = database.connect()
  cursor.execute(
    "UPDATE employees " \
    "SET " \
    "   first_name=%s, " \
    "   last_name=%s, " \
    "   age=%s, " \
    "   email=%s, " \
    "   company_id=%s " \
    "WHERE id = %s "
    "RETURNING *", 
    [
      employee_data["first_name"], 
      employee_data["last_name"], 
      employee_data["age"],
      employee_data["email"], 
      employee_data["company_id"],
      employee_data["employee_id"]
    ]
  )
  new_record = cursor.fetchone()
  connection.commit()
  return new_record

def delete(employee_id):
  connection, cursor = database.connect()
  cursor.execute(
    "DELETE FROM employees " \
    "WHERE id = %s", [employee_id]
  )
  connection.commit()