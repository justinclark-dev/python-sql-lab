# user.py

import database

def getAll():
    _, cursor = database.connect()
    cursor.execute("SELECT * FROM users")
    return cursor.fetchall()

def getUser():
    _, cursor = database.connect()
    cursor.execute("SELECT id FROM users LIMIT 1")
    return cursor.fetchone()

def insert(first_name, last_name, email, age):
    connection, cursor = database.connect()
    cursor.execute(
        "INSERT INTO users (first_name, last_name, email, age) VALUES (%s, %s, %s, %s)", 
        [first_name, last_name, email, age]
    )
    connection.commit()

def update(user_id, age):
    connection, cursor = database.connect()
    cursor.execute("UPDATE users SET age=%s WHERE id = %s", [age, user_id])
    connection.commit()

def delete(user_id):
    connection, cursor = database.connect()
    cursor.execute("DELETE FROM users WHERE id = %s", [user_id])
    connection.commit()