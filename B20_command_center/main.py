
from management import Management

management = Management()

while True:

    print("\n------------------------------------------")
    print("------------------------------------------")
    print("          B20 COMMAND CENTER")
    print("------------------------------------------")
    print("------------------------------------------")

    print("1. Add Student")
    print("2. View Student")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")

    print("\n6. Create Team")
    print("7. View Team")
    print("8. Update Team")
    print("9. Delete Team")

    print("\n10. Add Student to Team")
    print("11. Remove Student from Team")
    print("12. Assign Team Leader")

    print("13. View Report")
    print("14. Exit")

    print("------------------------------------------")
    print("------------------------------------------")

    choice = input("Enter your choice: ")

    if choice == "1":
        management.add_student()

    elif choice == "2":
        management.view_students()

    elif choice == "3":
        management.search_student()

    elif choice == "4":
        management.update_student()

    elif choice == "5":
        management.delete_student()

    elif choice == "6":
        management.create_team()

    elif choice == "7":
        management.view_teams()

    elif choice == "8":
        management.update_team()

    elif choice == "9":
        management.delete_team()

    elif choice == "10":
        management.assign_student()

    elif choice == "11":
        management.remove_student_from_team()

    elif choice == "12":
        management.assign_team_leader()

    elif choice == "13":
        management.view_reports()

    elif choice == "14":
        print("Thank you for using B20 Command Center!")
        break

    else:
        print("Invalid choice! Please try again.")
    