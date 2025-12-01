# crm.py

import users
import database

def main():
  print("No users yet:")
  print(users.getAll())

  users.insert('Justin', 'Clark', 'justin@gmail.com', 44)
  print("Inserted 1 user:\n", users.getAll())

  newUser = users.getUser()

  users.update(newUser, 45)
  print("Updated 1 user:\n", users.getAll())

  users.delete(newUser)
  print("Deleted 1 user:\n", users.getAll())

  database.close()

if __name__ == "__main__":
    main()