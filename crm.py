import psycopg2

db = 'sql_python_lab'
connection = psycopg2.connect(
  database = db
)
print(f'connected to {db}.')

cursor = connection.cursor()

cursor.execute(
  "INSERT INTO users (first_name, last_name, email, age) VALUES (%s, %s, %s, %s)", ['Justin', 'Clark', 'justin@gmail.com', 44]
)
connection.commit()

cursor.execute(
  "SELECT * FROM users"
)
print(cursor.fetchall())

print(f'closing connection to {db}.')
connection.close()