# crm.py
import textwrap
import employees
import database

def mainMenu():
  print(textwrap.dedent("""\
    Main Menu Options:
    
    \t1. Employee Section
    \t2. Company Section
    \t3. Quit Program
  """))

def employeeMenu():
  print(textwrap.dedent("""\
    Employee Menu Options:
    
    \t1. List All Employees
    \t2. Add New Employee
    \t3. Update Employee
    \t4. Delete Employee
    \t5. Return to Main Menu
  """))

def main():

  print(textwrap.dedent("""
    WELCOME to the CRM Tool
  """))

  running = True
  while running:

    mainMenu()

    mainOption = input("Chose an option: ")
    match mainOption:
      case '1':
        
        employeeMenu()
        employeeOption = input("Choose a sub option: ")
        match employeeOption:
          case '1':
            print("Listing employees...")
          case '2':
            print("Adding new employee...")
          case '3':
            print("Updating employee...")
          case '4':
            print("Deleting employee...")
          case '5':
            print("Returning to Main Menu...")
          case _:
            print("Choose a valid option!")
      case '2':
        print("Company Section Options")
      case '3':
        print("Closing Program.")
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