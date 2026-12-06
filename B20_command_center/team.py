
class Team:
    def __init__(self, group_number):
        self.__group_number = group_number
        self.__members = []
        self.__team_leader = None

    def get_group_number(self):
        return self.__group_number

    def get_members(self):
        return self.__members.copy()

    def get_team_leader(self):
        return self.__team_leader

    def set_group_number(self, group_number):
        self.__group_number = group_number

    # Add Member
    def add_member(self, student_id):
        if student_id in self.__members:
            print("Student already exists in this team.")
        else:
            self.__members.append(student_id)
            print("Student added successfully!")

    # Remove Member
    def remove_member(self, student_id):
        if student_id in self.__members:
            self.__members.remove(student_id)

            if self.__team_leader == student_id:
                self.__team_leader = None

            print("Student removed successfully!")
        else:
            print("Student not found in this team.")

    # Assign Leader
    def assign_leader(self, student_id):
        if student_id in self.__members:
            self.__team_leader = student_id
            print("Team leader assigned successfully!")
        else:
            print("Student is not a member of this team.")

    # Display Team
    def display_team(self):
        print("\n========== TEAM DETAILS ==========")
        print("Group Number:", self.__group_number)
        print("Total Members:", len(self.__members))
        print("Members:", self.__members)
        print("Team Leader:", self.__team_leader)
        print("==================================")


# Testing
# team1 = Team(1)
# team1.add_member(101)
# team1.add_member(102)
# team1.add_member(103)
# team1.assign_leader(101)
# team1.display_team()
# team1.remove_member(102)
# team1.display_team()
