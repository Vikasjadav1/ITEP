print("1. Write File")
print("2. Append File")
print("3. Read File")
print("4. Exit")

while True:

    try:
        choice = int(input("\nEnter choice: "))

        if choice == 1:
            with open("9.txt", "w") as f:
                data = input("Enter data: ")
                f.write(data)
                print("Data written successfully")

        elif choice == 2:
            with open("9.txt", "a") as f:
                data = input("Enter data: ")
                f.write(data + "\n")
                print("Data appended successfully")

        elif choice == 3:
            with open("9.txt", "r") as f:
                print("\nFile Content:")
                print(f.read())

        elif choice == 4:
            print("Exiting Notepad...")
            break

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter a valid number!")

    except OSError as e:
        print("Something went wrong:", e)