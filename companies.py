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
  cursor.execute("SELECT * FROM companies")
  return cursor.fetchall()

def getCompany(company_id):
  _, cursor = database.connect()
  cursor.execute(
    "SELECT * FROM companies " \
    "WHERE id = %s", [company_id]
  )
  return cursor.fetchone()

def insert(company_data):
  # Explanation for: 
  #     connection, cursor = database.connect()
  # Calls database.connect() and this time we 
  # capture both the connection and cursor. We 
  # need the connection object here because we'll 
  # need to call .commit() on it later.
  connection, cursor = database.connect()
  cursor.execute(
    "INSERT INTO companies "
    "(name, website) " \
    "VALUES (%s, %s)"
    "RETURNING *", 
    [
      company_data["name"], 
      company_data["website"]
    ]
  )
  new_record = cursor.fetchone()
  connection.commit()
  return new_record

def update(company_data):
  connection, cursor = database.connect()
  cursor.execute(
    "UPDATE companies " \
    "SET " \
    "   name=%s, " \
    "   website=%s " \
    "WHERE id = %s "
    "RETURNING *", 
    [
      company_data["name"], 
      company_data["website"], 
      company_data["company_id"]
    ]
  )
  new_record = cursor.fetchone()
  connection.commit()
  return new_record

def delete(company_id):
  connection, cursor = database.connect()
  cursor.execute(
    "DELETE FROM companies " \
    "WHERE id = %s", [company_id]
  )
  connection.commit()