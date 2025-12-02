import textwrap
import readline
import employees
import companies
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

"""
This function was created by Claude.
"""
def input_prompt(prompt, text=''):
    def hook():
        readline.insert_text(text)
        readline.redisplay()
    readline.set_pre_input_hook(hook)
    result = input(prompt)
    readline.set_pre_input_hook()
    return result
# ==============================================================================

def show_companies():
  companyList = companies.get_all()
  print("Company ID,  Name,  Website")
  for company in companyList:
    row = ""
    for data in company:
      row += str(data) + ",  "
    print(row.rstrip(','))

def input_company_data():
  input_name = input("Name: ")
  input_website = input("Website: ")

  company_data = {
    "name": input_name,
    "website": input_website,
  }

  new_company = companies.insert(company_data)
  print("New Company Entered:")
  print(new_company)

def edit_company_data():

  company = get_company()

  company_id = company[0]
  name_orig = company[1]
  website_orig = company[2]

  input_name = input_prompt("Name: ", name_orig)
  input_website = input_prompt("Website: ", website_orig)

  company_data = {
    "company_id": company_id,
    "name": input_name,
    "website": input_website
  }

  new_company = companies.update(company_data)
  print("New Company Entered:")
  print(new_company)
  

def get_company():
  company_id = input("Enter Company ID: ")
  return companies.getCompany(company_id)

def delete_company():
  company = get_company()
  print(company)
  companies.delete(company[0])
  print("Company Deleted.")

# ==============================================================================
def show_employees():
  employeeList = employees.get_all()
  print("Employee ID,  First Name,  Last Name,  Age,  Email,  Company ID")
  for employee in employeeList:
    row = ""
    for data in employee:
      row += str(data) + ",  "
    print(row.rstrip(','))

def input_employee_data():
  input_first_name = input("First Name: ")
  input_last_name = input("Last Name: ")
  input_email = input("Email: ")
  input_age = input("Age: ")
  input_company_id = input("Company: ")

  employee_data = {
    "first_name": input_first_name,
    "last_name": input_last_name,
    "email": input_email,
    "age": input_age,
    "company_id": input_company_id,
  }

  new_employee = employees.insert(employee_data)
  print("New Employee Entered:")
  print(new_employee)

def edit_employee_data():

  employee = get_employee()

  employee_id = employee[0]
  first_name_orig = employee[1]
  last_name_orig = employee[2]
  age_orig = employee[3]
  email_orig = employee[4]
  company_id_orig = employee[5]

  input_first_name = input_prompt("First Name: ", first_name_orig)
  input_last_name = input_prompt("Last Name: ", last_name_orig)
  input_age = input_prompt("Age: ", age_orig)
  input_email = input_prompt("Email: ", email_orig)
  input_company_id = input_prompt("Company Id: ", company_id_orig)

  employee_data = {
    "employee_id": employee_id,
    "first_name": input_first_name,
    "last_name": input_last_name,
    "age": input_age,
    "email": input_email,
    "company_id": input_company_id
  }

  new_employee = employees.update(employee_data)
  print("New Employee Entered:")
  print(new_employee)
  

def get_employee():
  employee_id = input("Enter Employee ID: ")
  return employees.get_employee(employee_id)

def delete_employee():
  employee = get_employee()
  print(employee)
  employees.delete(employee[0])
  print("Employee Deleted.")

def main():

  print(textwrap.dedent("""
    WELCOME to the CRM Tool
  """))

  viewing_main_menu = True
  while viewing_main_menu:

    print_main_menu()

    mainOption = input("Chose an option: ").strip()
    match mainOption:

      case '1':

        viewing_employee_submenu = True
        while viewing_employee_submenu:
        
          print_employee_submenu()
          employee_option = input("Choose a sub option: ").strip()
          match employee_option:
            case '1':
              print("\n\tListing employees...")
              show_employees()
            case '2':
              print("\n\tAdding new employee...")
              input_employee_data()
            case '3':
              print("\n\tUpdating employee...")
              edit_employee_data()
            case '4':
              print("\n\tDeleting employee...")
              delete_employee()
            case '5':
              print("\n\tReturning to Main Menu...")
              viewing_employee_submenu = False
            case _:
              print("\n\tChoose a valid option!")

      case '2':

        viewing_company_submenu = True
        while viewing_company_submenu:

          print_company_submenu()
          company_option = input("Choose a sub option: ").strip()
          match company_option:
            case '1':
              print("\n\tListing companies...")
              show_companies()
            case '2':
              print("\n\tAdding new company...")
              input_company_data()
            case '3':
              print("\n\tUpdating company...")
              edit_company_data()
            case '4':
              print("\n\tDeleting company...")
              delete_company()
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

  database.close()

if __name__ == "__main__":
    main()