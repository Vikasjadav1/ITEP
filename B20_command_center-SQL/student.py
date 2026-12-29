
class Student:
    def __init__(self, student_id, student_name, technical_skill, soft_skill):
        self.__student_id = student_id
        self.__student_name = student_name
        self.__technical_skill = technical_skill
        self.__soft_skill = soft_skill

    # Getter methods
    def get_student_id(self):
        return self.__student_id

    def get_student_name(self):
        return self.__student_name

    def get_technical_skill(self):
        return self.__technical_skill

    def get_soft_skill(self):
        return self.__soft_skill

    def display_details(self):
        print(f"\nStudent ID: {self.__student_id}")
        print(f"Student Name: {self.__student_name}")
        print(f"Technical Skill: {self.__technical_skill}")
        print(f"Soft Skill: {self.__soft_skill}")

    def update_details(self, name, technical_skill, soft_skill):
        self.__student_name = name
        self.__technical_skill = technical_skill
        self.__soft_skill = soft_skill


# Testing
# student1 = Student(101, "Vikas", "Advanced", "Average")
# student1.display_details()
# student1.update_details("Jayant", "Advanced", "Average")
# student1.display_details()
