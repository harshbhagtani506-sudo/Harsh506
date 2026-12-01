class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_details(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Employee(Person):
    def __init__(self, name, age, emp_id, salary):
        super().__init__(name, age)
        self.emp_id = emp_id
        self.salary = salary

    def show_details(self):
        print("\nEmployee Details:")
        super().show_details()
        print("Employee ID:", self.emp_id)
        print("Salary: $", self.salary)


class Manager(Employee):
    def __init__(self, name, age, emp_id, salary, department):
        super().__init__(name, age, emp_id, salary)
        self.department = department

    def show_details(self):
        print("\nManager Details:")
        super().show_details()
        print("Department:", self.department)


# Main Program
persons = []
employees = []
managers = []

while True:
    print("\n--- Employee Management System ---")
    print("1. Create a Person")
    print("2. Create an Employee")
    print("3. Create a Manager")
    print("4. Show Details")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))

        p = Person(name, age)
        persons.append(p)

        print("Person created with name:", name,
              "and age:", age)

    elif choice == "2":
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        emp_id = input("Enter Employee ID: ")
        salary = float(input("Enter Salary: "))

        e = Employee(name, age, emp_id, salary)
        employees.append(e)

        print("Employee created successfully!")

    elif choice == "3":
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        emp_id = input("Enter Employee ID: ")
        salary = float(input("Enter Salary: "))
        department = input("Enter Department: ")

        m = Manager(name, age, emp_id, salary, department)
        managers.append(m)

        print("Manager created successfully!")

    elif choice == "4":
        print("\nChoose details to show:")
        print("1. Person")
        print("2. Employee")
        print("3. Manager")

        sub_choice = input("Enter your choice: ")

        if sub_choice == "1":
            for p in persons:
                print("\nPerson Details:")
                p.show_details()

        elif sub_choice == "2":
            for e in employees:
                e.show_details()

        elif sub_choice == "3":
            for m in managers:
                m.show_details()

        else:
            print("Invalid choice!")

    elif choice == "5":
        print("Exiting the system.")
        print("All resources have been freed.")
        print("Goodbye!")
        break

    else:
        print("Invalid choice! Please try again.")
