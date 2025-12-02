# crm.py
import textwrap
import employees
import database

def print_main_menu():
  print(textwrap.dedent("""
    Main Menu Options:
    
    \t1. Employee Section
    \t2. Company Section
    \t3. Quit Program
  """))

def print_employee_submenu():
  print(textwrap.dedent("""
    Employee Menu Options:
    
    \t1. List All Employees
    \t2. Add New Employee
    \t3. Update Employee
    \t4. Delete Employee
    \t5. Return to Main Menu
  """))

def print_company_submenu():
  print(textwrap.dedent("""
    Company Menu Options:
    
    \t1. List All Companies
    \t2. Add New Company
    \t3. Update Company
    \t4. Delete Company
    \t5. Return to Main Menu
  """))

def input_employee_data():
  input_first_name = input("First Name: ")
  input_last_name = input("Last Name: ")
  input_email = input("Email: ")
  input_age = input("Age: ")
  # input_company_id = input("Company: ")

  employee_data = {
    "first_name": input_first_name,
    "last_name": input_last_name,
    "email": input_email,
    "age": input_age
    # "company_id": input_company_id,
  }

  return employee_data

def main():

  print(textwrap.dedent("""
    WELCOME to the CRM Tool
  """))

  viewing_main_menu = True
  while viewing_main_menu:

    print_main_menu()

    mainOption = input("Chose an option: ")
    match mainOption:

      case '1':

        viewing_employee_submenu = True
        while viewing_employee_submenu:
        
          print_employee_submenu()
          employee_option = input("Choose a sub option: ")
          match employee_option:
            case '1':
              print("\n\tListing employees...")
              print(employees.getAll())
            case '2':
              print("\n\tAdding new employee...")
              print(employees.insert(input_employee_data()))
            case '3':
              print("\n\tUpdating employee...")
            case '4':
              print("\n\tDeleting employee...")
            case '5':
              print("\n\tReturning to Main Menu...")
              viewing_employee_submenu = False
            case _:
              print("\n\tChoose a valid option!")

      case '2':

        viewing_company_submenu = True
        while viewing_company_submenu:

          print_company_submenu()
          company_option = input("Choose a sub option: ")
          match company_option:
            case '1':
              print("\n\tListing companies...")
            case '2':
              print("\n\tAdding new company...")
            case '3':
              print("\n\tUpdating company...")
            case '4':
              print("\n\tDeleting company...")
            case '5':
              print("\n\tReturning to Main Menu...")
              viewing_company_submenu = False
            case _:
              print("\n\tChoose a valid option!")

      case '3':
        print("\n\tClosing Program.\n")
        viewing_main_menu = False

      case _:
        print("Choose a valid option!")


    # print("No employees yet:")
    # print(employees.getAll())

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