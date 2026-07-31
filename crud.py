employees = []

while True:
    print("\n==== Employee Management System ====")
    print("1. Add Employee")
    print("2. View employees")
    print("3. Update Employee")
    print("4. Delete Employee")
    print("5. Exit")

    choice = input("Enter your choice: ")

# CREATE
    if choice == "1":
        name = input("Enter employee name: ")
        employees.append(name)
        print("Employee added successfully!")

# READ
    elif choice == "2":
        if len(employees) == 0:
            print("No employees found.")
        else:
            print("\nEmployee List:")
            for i in range(len(employees)):
                print(i + 1, ".", employees[i])

# UPDATE
    elif choice == "3":
        if len(employees) == 0:
            print("No employees to update.")
        else:
            print("\nEmployee List:")
            for i in range(len(employees)):
                print(i + 1, ".", employees[i])

            num = int(input("Enter employee number: "))
            new_name = input("Enter new employee name: ")

            employees[num - 1] = new_name
            print("Employee updated successfully!")

# DELETE
    elif choice == "4":
        if len(employees) == 0:
            print("No employees to delete.")
        else:
            print("\nEmployee List:")
            for i in range(len(employees)):
                print(i + 1, ".", employees[i])

            num = int(input("Enter employee number: "))

            if num >= 1 and num <= len(employees):
                deleted = employees.pop(num - 1)
                print(deleted," deleted successfully!")
            else: 
                print("Invalid employee number.")
                
    elif choice == "5":
        print("Thank you!")
        break

#INVALID CHOICE
    else:
        print("Invalid choice.")