import psycopg2

db = 'sql_python_lab'
connection = psycopg2.connect(
  database = db
)
print(f'connected to {db}.')

cursor = connection.cursor()

def getAll():
  cursor.execute(
    "SELECT * FROM users"
  )
  print(cursor.fetchall())

print("No users yet:")
getAll()

cursor.execute(
  "INSERT INTO users (first_name, last_name, email, age) " \
  "VALUES (%s, %s, %s, %s)", 
  ['Justin', 'Clark', 'justin@gmail.com', 44]
)
connection.commit()
print("Inserted 1 user:")
getAll()

cursor.execute("UPDATE users SET age=%s WHERE id = %s", [45, 1001])
connection.commit()
print("Updated 1 user:")
getAll()

cursor.execute("DELETE FROM users WHERE id = %s", [1001])
connection.commit()
print("Deleted 1 user:")
getAll()

print(f'closing connection to {db}.')
connection.close()