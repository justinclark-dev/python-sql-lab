# crm.py
import textwrap
import employees
import database

def main():

  print(textwrap.dedent("""\n 
    WELCOME to the CRM Tool \n
    \n
    \t1. Employee Section
    \t2. Company Section
    \t3. Quit Program
  """))

  running = True
  while running:

    mainOption = input("Chose an option:")
    match mainOption:
      case '1':
        print("You chose 1")
      case '2':
        print("You chose 2")
      case '3':
        print("You chose 3 (Quit)")
        running = False
      case _:
        print("Choose a valid option!")


    # print("No employees yet:")
    print(employees.getAll())

    # employees.insert('first_name', 'last_name', 'email', 'age')
    # print("Inserted 1 employee:\n", employees.getAll())

    # newEmployee = employees.getEmployee()

    # employees.update(newEmployee, 45)
    # print("Updated 1 employee:\n", employees.getAll())

    # employees.delete(newEmployee)
    # print("Deleted 1 employee:\n", employees.getAll())

  database.close()

if __name__ == "__main__":
    main()