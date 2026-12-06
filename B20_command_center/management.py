
import json
import os

from student import Student
from team import Team


class Management:

    def __init__(self):
        self.students = []
        self.teams = []
        self.load_data()

    # Save data in JSON
    def save_data(self):
        data = {
            "students": [],
            "teams": []
        }

        for student in self.students:
            data["students"].append({
                "student_id": student.get_student_id(),
                "student_name": student.get_student_name(),
                "technical_skill": student.get_technical_skill(),
                "soft_skill": student.get_soft_skill()
            })

        for team in self.teams:
            data["teams"].append({
                "group_number": team.get_group_number(),
                "members": team.get_members(),
                "team_leader": team.get_team_leader()
            })

        with open("data.json", "w") as file:
            json.dump(data, file, indent=4)

    # Load data from JSON
    def load_data(self):
        if not os.path.exists("data.json"):
            return

        try:
            with open("data.json", "r") as file:
                data = json.load(file)

            for item in data.get("students", []):
                student = Student(
                    item["student_id"],
                    item["student_name"],
                    item["technical_skill"],
                    item["soft_skill"]
                )

                self.students.append(student)

            for item in data.get("teams", []):
                team = Team(item["group_number"])
                
                for student_id in item.get("members", []):
                    team.add_member(student_id)

                team_leader = item.get("team_leader")

                if team_leader is not None:
                    team.assign_leader(team_leader)
                
                self.teams.append(team)

            print("Previous data loaded successfully!")

        except (json.JSONDecodeError, KeyError, TypeError):
            print("Unable to load data.json. File data may be corrupted.")

    # Add Student
    def add_student(self):
        student_id = int(input("Enter Student ID: "))

        for student in self.students:
            if student.get_student_id() == student_id:
                print("Student ID already exists!")
                return

        student_name = input("Enter Student Name: ")
        technical_skill = input("Enter Technical Skill: ")
        soft_skill = input("Enter Soft Skill: ")

        student = Student(
            student_id,
            student_name,
            technical_skill,
            soft_skill
        )

        self.students.append(student)
        self.save_data()

        print("Student added successfully!")

    # View Students
    def view_students(self):
        if not self.students:
            print("No students available.")
            return

        for student in self.students:
            student.display_details()

    # Search Student
    def search_student(self):
        student_id = int(input("Enter Student ID: "))

        for student in self.students:
            if student.get_student_id() == student_id:
                student.display_details()
                return

        print("Student not found!")

    # Update Student
    def update_student(self):
        student_id = int(input("Enter Student ID: "))

        for student in self.students:
            if student.get_student_id() == student_id:

                name = input("Enter New Name: ")
                technical_skill = input("Enter New Technical Skill: ")
                soft_skill = input("Enter New Soft Skill: ")

                student.update_details(
                    name,
                    technical_skill,
                    soft_skill
                )

                self.save_data()
                print("Student updated successfully!")
                return

        print("Student not found!")

    # Delete Student
    def delete_student(self):
        student_id = int(input("Enter Student ID: "))

        for student in self.students:
            if student.get_student_id() == student_id:

                for team in self.teams:
                    if student_id in team.get_members():
                        team.remove_member(student_id)

                self.students.remove(student)
                self.save_data()

                print("Student deleted successfully!")
                return

        print("Student not found!")

    # Create Team
    def create_team(self):
        group_number = int(input("Enter Group Number: "))

        for team in self.teams:
            if team.get_group_number() == group_number:
                print("Team already exists!")
                return

        team = Team(group_number)
        self.teams.append(team)
        self.save_data()

        print("Team created successfully!")

    # View Teams
    def view_teams(self):
        if not self.teams:
            print("No teams available.")
            return

        for team in self.teams:
            team.display_team()

    # Update Team
    def update_team(self):
        group_number = int(input("Enter Existing Group Number: "))

        selected_team = None

        for team in self.teams:
            if team.get_group_number() == group_number:
                selected_team = team
                break

        if selected_team is None:
            print("Team not found!")
            return

        new_group_number = int(input("Enter New Group Number: "))

        for team in self.teams:
            if team.get_group_number() == new_group_number:
                print("This Group Number already exists!")
                return

        selected_team.set_group_number(new_group_number)

        self.save_data()
        print("Team updated successfully!")

    # Delete Team
    def delete_team(self):
        group_number = int(input("Enter Group Number: "))

        for team in self.teams:
            if team.get_group_number() == group_number:

                self.teams.remove(team)
                self.save_data()

                print("Team deleted successfully!")
                return

        print("Team not found!")

    # Assign Student to Team
    def assign_student(self):
        student_id = int(input("Enter Student ID: "))
        group_number = int(input("Enter Group Number: "))

        student_exists = False
        selected_team = None

        for student in self.students:
            if student.get_student_id() == student_id:
                student_exists = True
                break

        if not student_exists:
            print("Student not found!")
            return

        for team in self.teams:

            if student_id in team.get_members():
                print("Student already belongs to a team!")
                return

            if team.get_group_number() == group_number:
                selected_team = team

        if selected_team is None:
            print("Team not found!")
            return

        selected_team.add_member(student_id)
        self.save_data()

    # Remove Student from Team
    def remove_student_from_team(self):
        student_id = int(input("Enter Student ID: "))

        for team in self.teams:
            if student_id in team.get_members():

                team.remove_member(student_id)
                self.save_data()
                return

        print("Student is not assigned to any team!")

    # Assign Team Leader
    def assign_team_leader(self):
        group_number = int(input("Enter Group Number: "))
        student_id = int(input("Enter Student ID: "))

        for team in self.teams:
            if team.get_group_number() == group_number:

                team.assign_leader(student_id)
                self.save_data()
                return

        print("Team not found!")

    # Generate Balanced Teams
    def generate_balanced_teams(self):
        print("Smart Team Formation will be implemented soon!")

    # View Reports
    def view_reports(self):
        print("\n========== BATCH REPORT ==========")

        print("Total Students:", len(self.students))
        print("Total Teams:", len(self.teams))

        assigned = 0

        for team in self.teams:
            assigned += len(team.get_members())

        unassigned = len(self.students) - assigned

        print("Assigned Students:", assigned)
        print("Unassigned Students:", unassigned)

        print("\n========== TEAM REPORT ==========")

        for team in self.teams:
            print("\nGroup Number:", team.get_group_number())
            print("Total Members:", len(team.get_members()))
            print("Team Members:", team.get_members())
            print("Team Leader:", team.get_team_leader())

        print("\n=================================")
