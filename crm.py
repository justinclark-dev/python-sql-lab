# crm.py
import textwrap
import employees
import database

def main_menu():
  print(textwrap.dedent("""\
    Main Menu Options:
    
    \t1. Employee Section
    \t2. Company Section
    \t3. Quit Program
  """))

def employee_sub_menu():
  print(textwrap.dedent("""\
    Employee Menu Options:
    
    \t1. List All Employees
    \t2. Add New Employee
    \t3. Update Employee
    \t4. Delete Employee
    \t5. Return to Main Menu
  """))

def company_sub_menu():
  print(textwrap.dedent("""\
    Company Menu Options:
    
    \t1. List All Companies
    \t2. Add New Company
    \t3. Update Company
    \t4. Delete Company
    \t5. Return to Main Menu
  """))

def main():

  print(textwrap.dedent("""
    WELCOME to the CRM Tool
  """))

  running = True
  while running:

    main_menu()

    mainOption = input("Chose an option: ")
    match mainOption:
      
      case '1':
        employee_sub_menu()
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
        company_sub_menu()
        companyOption = input("Choose a sub option: ")
        match companyOption:
          case '1':
            print("Listing companies...")
          case '2':
            print("Adding new company...")
          case '3':
            print("Updating company...")
          case '4':
            print("Deleting company...")
          case '5':
            print("Returning to Main Menu...")
          case _:
            print("Choose a valid option!")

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