
from database import create_connection
from student import Student


class Management:

    def __init__(self):
        self.connection = create_connection()

    # Check Database Connection
    def check_connection(self):
        if self.connection is None or not self.connection.is_connected():
            print("Database connection is not available!")
            return False
        return True

    # Add Student
    def add_student(self):

        if not self.check_connection():
            return

        student_id = int(input("Enter Student ID: "))
        student_name = input("Enter Student Name: ")
        technical_skill = input("Enter Technical Skill: ")
        soft_skill = input("Enter Soft Skill: ")

        query = """
        INSERT INTO students
        (student_id, student_name, technical_skill, soft_skill)
        VALUES (%s, %s, %s, %s)
        """

        cursor = self.connection.cursor()

        try:
            cursor.execute(query, (
                student_id,
                student_name,
                technical_skill,
                soft_skill
            ))

            self.connection.commit()
            print("Student added successfully!")

        except Exception as e:
            self.connection.rollback()
            print("Error:", e)

        finally:
            cursor.close()

    # View Students
    def view_students(self):

        if not self.check_connection():
            return

        query = "SELECT * FROM students"

        cursor = self.connection.cursor()

        cursor.execute(query)
        records = cursor.fetchall()

        if not records:
            print("No students available.")

        else:
            for row in records:
                student = Student(
                    row[0],
                    row[1],
                    row[2],
                    row[3]
                )
                student.display_details()

        cursor.close()

    # Search Student
    def search_student(self):

        if not self.check_connection():
            return

        student_id = int(input("Enter Student ID: "))

        query = "SELECT * FROM students WHERE student_id = %s"

        cursor = self.connection.cursor()
        cursor.execute(query, (student_id,))

        row = cursor.fetchone()

        if row:
            student = Student(
                row[0],
                row[1],
                row[2],
                row[3]
            )
            student.display_details()

        else:
            print("Student not found!")

        cursor.close()

    # Update Student
    def update_student(self):

        if not self.check_connection():
            return

        student_id = int(input("Enter Student ID: "))

        cursor = self.connection.cursor()

        cursor.execute(
            "SELECT student_id FROM students WHERE student_id = %s",
            (student_id,)
        )

        if cursor.fetchone() is None:
            print("Student not found!")
            cursor.close()
            return

        name = input("Enter New Name: ")
        technical_skill = input("Enter New Technical Skill: ")
        soft_skill = input("Enter New Soft Skill: ")

        query = """
        UPDATE students
        SET student_name = %s,
            technical_skill = %s,
            soft_skill = %s
        WHERE student_id = %s
        """

        try:
            cursor.execute(query, (
                name,
                technical_skill,
                soft_skill,
                student_id
            ))

            self.connection.commit()
            print("Student updated successfully!")

        except Exception as e:
            self.connection.rollback()
            print("Error:", e)

        finally:
            cursor.close()

    # Delete Student
    def delete_student(self):

        if not self.check_connection():
            return

        student_id = int(input("Enter Student ID: "))

        query = "DELETE FROM students WHERE student_id = %s"

        cursor = self.connection.cursor()

        try:
            cursor.execute(query, (student_id,))

            if cursor.rowcount > 0:
                self.connection.commit()
                print("Student deleted successfully!")

            else:
                self.connection.rollback()
                print("Student not found!")

        except Exception as e:
            self.connection.rollback()
            print("Error:", e)

        finally:
            cursor.close()

    # Create Team
    def create_team(self):

        if not self.check_connection():
            return

        group_number = int(input("Enter Group Number: "))

        query = "INSERT INTO teams (group_number) VALUES (%s)"

        cursor = self.connection.cursor()

        try:
            cursor.execute(query, (group_number,))
            self.connection.commit()

            print("Team created successfully!")

        except Exception as e:
            self.connection.rollback()
            print("Error:", e)

        finally:
            cursor.close()
 
    # View Teams
    def view_teams(self):

        if not self.check_connection():
            return

        query = """
        SELECT group_number, team_leader_id
        FROM teams
        ORDER BY group_number
        """

        cursor = self.connection.cursor()
        cursor.execute(query)

        teams = cursor.fetchall()

        if not teams:
            print("No teams available.")
            cursor.close()
            return

        for team in teams:

            group_number = team[0]
            team_leader = team[1]

            member_query = """
            SELECT student_id
            FROM team_members
            WHERE group_number = %s
            """

            cursor.execute(member_query, (group_number,))
            members = cursor.fetchall()

            print("\n========== TEAM DETAILS ==========")
            print("Group Number:", group_number)
            print("Total Members:", len(members))
            print("Members:", [member[0] for member in members])
            print("Team Leader:", team_leader)
            print("==================================")

        cursor.close()

    # Update Team
    def update_team(self):

        if not self.check_connection():
            return

        group_number = int(input("Enter Existing Group Number: "))

        cursor = self.connection.cursor()

        cursor.execute(
            "SELECT team_leader_id FROM teams WHERE group_number = %s",
            (group_number,)
        )

        result = cursor.fetchone()

        if result is None:
            print("Team not found!")
            cursor.close()
            return

        new_group_number = int(input("Enter New Group Number: "))

        if new_group_number == group_number:
            print("Group Number is unchanged!")
            cursor.close()
            return

        cursor.execute(
            "SELECT group_number FROM teams WHERE group_number = %s",
            (new_group_number,)
        )

        if cursor.fetchone():
            print("This Group Number already exists!")
            cursor.close()
            return

        team_leader = result[0]

        try:
            # Create new team temporarily
            cursor.execute(
                "INSERT INTO teams (group_number) VALUES (%s)",
                (new_group_number,)
            )

            # Move all members to new team
            cursor.execute(
                """
                UPDATE team_members
                SET group_number = %s
                WHERE group_number = %s
                """,
                (new_group_number, group_number)
            )

            # Assign previous leader to new team
            cursor.execute(
                """
                UPDATE teams
                SET team_leader_id = %s
                WHERE group_number = %s
                """,
                (team_leader, new_group_number)
            )

            # Delete old team
            cursor.execute(
                "DELETE FROM teams WHERE group_number = %s",
                (group_number,)
            )

            self.connection.commit()
            print("Team updated successfully!")

        except Exception as e:
            self.connection.rollback()
            print("Error:", e)

        finally:
            cursor.close()

    # Delete Team
    def delete_team(self):

        if not self.check_connection():
            return

        group_number = int(input("Enter Group Number: "))

        cursor = self.connection.cursor()

        try:
            cursor.execute(
                "DELETE FROM teams WHERE group_number = %s",
                (group_number,)
            )

            if cursor.rowcount > 0:
                self.connection.commit()
                print("Team deleted successfully!")

            else:
                self.connection.rollback()
                print("Team not found!")

        except Exception as e:
            self.connection.rollback()
            print("Error:", e)

        finally:
            cursor.close()

    # Assign Student to Team
    def assign_student(self):

        if not self.check_connection():
            return

        student_id = int(input("Enter Student ID: "))
        group_number = int(input("Enter Group Number: "))

        cursor = self.connection.cursor()

        try:
            # Check student
            cursor.execute(
                "SELECT student_id FROM students WHERE student_id = %s",
                (student_id,)
            )

            if cursor.fetchone() is None:
                print("Student not found!")
                return

            # Check team
            cursor.execute(
                "SELECT group_number FROM teams WHERE group_number = %s",
                (group_number,)
            )

            if cursor.fetchone() is None:
                print("Team not found!")
                return

            # Check existing membership
            cursor.execute(
                "SELECT group_number FROM team_members WHERE student_id = %s",
                (student_id,)
            )

            if cursor.fetchone():
                print("Student already belongs to a team!")
                return

            # Assign student
            cursor.execute(
                """
                INSERT INTO team_members (group_number, student_id)
                VALUES (%s, %s)
                """,
                (group_number, student_id)
            )

            self.connection.commit()
            print("Student assigned to team successfully!")

        except Exception as e:
            self.connection.rollback()
            print("Error:", e)

        finally:
            cursor.close()

    # Remove Student from Team
    def remove_student_from_team(self):

        if not self.check_connection():
            return

        student_id = int(input("Enter Student ID: "))

        cursor = self.connection.cursor()

        try:
            cursor.execute(
                """
                SELECT group_number
                FROM team_members
                WHERE student_id = %s
                """,
                (student_id,)
            )

            result = cursor.fetchone()

            if result is None:
                print("Student is not assigned to any team!")
                return

            group_number = result[0]

            # Remove student
            cursor.execute(
                """
                DELETE FROM team_members
                WHERE student_id = %s AND group_number = %s
                """,
                (student_id, group_number)
            )

            # Remove leader if the same student was leader
            cursor.execute(
                """
                UPDATE teams
                SET team_leader_id = NULL
                WHERE group_number = %s AND team_leader_id = %s
                """,
                (group_number, student_id)
            )

            self.connection.commit()
            print("Student removed successfully!")

        except Exception as e:
            self.connection.rollback()
            print("Error:", e)

        finally:
            cursor.close()

    # Assign Team Leader
    def assign_team_leader(self):

        if not self.check_connection():
            return

        group_number = int(input("Enter Group Number: "))
        student_id = int(input("Enter Student ID: "))

        cursor = self.connection.cursor()

        try:
            # Check team membership
            cursor.execute(
                """
                SELECT student_id
                FROM team_members
                WHERE group_number = %s AND student_id = %s
                """,
                (group_number, student_id)
            )

            if cursor.fetchone() is None:
                print("Student is not a member of this team!")
                return

            # Assign leader
            cursor.execute(
                """
                UPDATE teams
                SET team_leader_id = %s
                WHERE group_number = %s
                """,
                (student_id, group_number)
            )

            self.connection.commit()
            print("Team leader assigned successfully!")

        except Exception as e:
            self.connection.rollback()
            print("Error:", e)

        finally:
            cursor.close()

    # Generate Balanced Teams
    def generate_balanced_teams(self):
        print("Smart Team Formation will be implemented soon!")

    # View Reports
    def view_reports(self):

        if not self.check_connection():
            return

        cursor = self.connection.cursor()

        print("\n========== BATCH REPORT ==========")

        cursor.execute("SELECT COUNT(*) FROM students")
        total_students = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM teams")
        total_teams = cursor.fetchone()[0]

        cursor.execute(
            "SELECT COUNT(DISTINCT student_id) FROM team_members"
        )
        assigned = cursor.fetchone()[0]

        unassigned = total_students - assigned

        print("Total Students:", total_students)
        print("Total Teams:", total_teams)
        print("Assigned Students:", assigned)
        print("Unassigned Students:", unassigned)

        print("\n========== TEAM REPORT ==========")

        cursor.execute(
            """
            SELECT
                t.group_number,
                t.team_leader_id,
                COUNT(tm.student_id)
            FROM teams t
            LEFT JOIN team_members tm
            ON t.group_number = tm.group_number
            GROUP BY t.group_number, t.team_leader_id
            ORDER BY t.group_number
            """
        )

        reports = cursor.fetchall()

        for row in reports:

            group_number = row[0]
            team_leader = row[1]
            total_members = row[2]

            cursor.execute(
                """
                SELECT student_id
                FROM team_members
                WHERE group_number = %s
                """,
                (group_number,)
            )

            members = cursor.fetchall()

            print("\nGroup Number:", group_number)
            print("Total Members:", total_members)
            print("Team Members:", [member[0] for member in members])
            print("Team Leader:", team_leader)

        print("\n=================================")

        cursor.close()
