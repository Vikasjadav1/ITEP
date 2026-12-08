print("1. Add Student")
print("2. Search Student")
print("3. Update Marks")
print("4. Exit")

while True:
    try:
        choice = int(input("\nEnter choice: "))

        if choice == 1:
            with open("10.txt", "a") as f:
                data = input("Enter student data (101 Rahul 85): ")
                f.write(data + "\n")
            print("Student added successfully!")

        elif choice == 2:
            student_id = input("Enter student ID: ")
            found = False
            with open("10.txt", "r") as f:
                for line in f:
                    data = line.split()
                    if data[0] == student_id:
                        print("Student ID:", data[0])
                        print("Student Name:", data[1])
                        print("Student Marks:", data[2])

                        found = True
                        break

            if not found:
                print("Student not found!")

        elif choice == 3:
            student_id = input("Enter student ID: ")
            students = []
            found = False

            with open("10.txt", "r") as f:
                for line in f:
                    data = line.split()
                    if data[0] == student_id:

                        marks = input("Enter new marks: ")
                        data[2] = marks
                        found = True
                    students.append(" ".join(data))

            if found:
                with open("10.txt", "w") as f:

                    for student in students:
                        f.write(student + "\n")
                print("Marks updated successfully!")
            else:
                print("Student not found!")

        elif choice == 4:
            print("Exiting Student Record System...")
            break

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter a valid number!")

    except OSError as e:
        print("Something went wrong:", e)