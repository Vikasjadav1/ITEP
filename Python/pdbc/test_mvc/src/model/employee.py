class Employee:
    def __init__(self,id=None,name=None,age=None,salary=None):
        self.id = id
        self.name = name
        self.age = age
        self.salary = salary

    def __str__(self):
       return f"{self.id}:{self.name}:{self.age}:{self.salary}"    