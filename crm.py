import psycopg2

connection = psycopg2.connect(
  database = 'sql_python_lab'
)

print('connected. closing connection.')