# crm.py

import employees
import database

def main():
  print("No employees yet:")
  print(employees.getAll())

  employees.insert('Justin', 'Clark', 'justin@gmail.com', 44)
  print("Inserted 1 employee:\n", employees.getAll())

  newEmployee = employees.getEmployee()

  employees.update(newEmployee, 45)
  print("Updated 1 employee:\n", employees.getAll())

  employees.delete(newEmployee)
  print("Deleted 1 employee:\n", employees.getAll())

  database.close()

if __name__ == "__main__":
    main()