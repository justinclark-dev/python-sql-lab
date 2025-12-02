# This page was created with Claude.
# I needed help to separate the connection 
# logic from my sql queries.

import psycopg2

# Creates module-level variables
db = 'sql_python_lab'
connection = None
cursor = None

def connect():
    # Tells Python we want to modify the module-level connection 
    # and cursor variables (not create new local ones). Without global, 
    # Python would create new local variables inside this function.
    global connection, cursor
    # Checks if we already have a connection. If connection is still 
    # None, we need to create one. If it already exists, we'll skip the 
    # connection code and just return the existing connection.
    if connection is None:
        connection = psycopg2.connect(database=db)
        cursor = connection.cursor()
        # print(f'connected to {db}.')
    return connection, cursor

def close():
    global connection
    # Checks if a connection exists. This is a "truthy" check - None is 
    # falsy, so this only runs if we actually have a connection to close.
    if connection:
        # print(f'closing connection to {db}.')
        connection.close()
        connection = None