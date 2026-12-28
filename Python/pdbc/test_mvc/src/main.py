
from src.model.employee import Employee
from src.dao.employee_dao import EmployeeDAO

while True:
    print("\n1 for insertion")
    print("2 for select")
    print("3 for delete")
    print("4 for update")
    print("0 for exit")

    choice = int(input("Enter your choice : "))

    if choice == 1:
        name = input("Enter name : ")
        age = int(input("Enter age : "))
        salary = float(input("Enter salary : "))

        emp = Employee(name=name, age=age, salary=salary)

        status = EmployeeDAO.insert(emp)
        print("Record inserted") if status else print("Something wrong..")

    elif choice == 2:
        employee_list = EmployeeDAO.fetch_all()

        for emp in employee_list:
            print(emp)

    elif choice == 3:
        emp_id = int(input("Enter employee ID to delete : "))

        status = EmployeeDAO.delete(emp_id)
        print("Record deleted successfully") if status else print("Employee not found")

    elif choice == 4:
        emp_id = int(input("Enter employee ID to update : "))
        name = input("Enter new name : ")
        age = int(input("Enter new age : "))
        salary = float(input("Enter new salary : "))

        emp = Employee(id=emp_id, name=name, age=age, salary=salary)

        status = EmployeeDAO.update(emp)
        print("Record updated successfully") if status else print("Employee not found")

    elif choice == 0:
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
