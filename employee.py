class Employee:
    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

class EmployeeManager:
    def __init__(self):
        self.employees = []

    def add_employee(self):
        try:
            emp_id = int(input("Enter Employee ID: "))
            for emp in self.employees:
                if emp.emp_id == emp_id:
                    print("Employee ID already exists. Try again.")
                    return
            
            name = input("Enter Employee Name: ")
            if name.strip() == "":
                print("Name cannot be empty")
                return
                
            department = input("Enter Department: ")
            salary = int(input("Enter Salary: "))
            
            emp = Employee(emp_id, name, department, salary)
            self.employees.append(emp)
            print("Employee added successfully!")
        except ValueError:
            print("Invalid input! Please enter numbers for ID and Salary.")

    def list_employee(self):
        if not self.employees:
            print("No employees found")
            return
        
        print("\n--- Employee List ---")
        for emp in self.employees:
            print(f"ID: {emp.emp_id} | Name: {emp.name} | Dept: {emp.department} | Salary: {emp.salary}")
    def Update_employee(self):
        try:
            emp_id = int(input("Enter Employee ID to update: "))
            for emp in self.employees:
                if emp.emp_id == emp_id:
                    emp.name = input("Enter new Name: ")
                    emp.department = input("Enter new Department: ")
                    emp.salary = int(input("Enter new Salary: "))
                    print("Employee updated successfully!")
                    return
            print("Employee ID not found.")
        except ValueError:
            print("Invalid input!")

    def Delete_employee(self):
        try:
            emp_id = int(input("Enter Employee ID to delete: "))
            for emp in self.employees:
                if emp.emp_id == emp_id:
                    self.employees.remove(emp)
                    print("Employee deleted successfully!")
                    return
            print("Employee ID not found.")
        except ValueError:
            print("Invalid input!")
manager = EmployeeManager()

while True:
    print("\n1. Add Employee")
    print("2. List Employee")
    print("3. Update Employee")
    print("4. Delete Employee")
    print("5. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        manager.add_employee()
    elif choice == "2":
        manager.list_employee()
    elif choice == "3":
        manager.Update_employee()
    elif choice == "4":
        manager.Delete_employee()
    elif choice == "5":
        print("Exiting program...")
        break
    else:
        print("Invalid choice! Try again.")