class student:
    def __init__(self,name,department):
        self.name=name
        self.department=department

    def display(self):
        print (f"Name:{self.name}\nDepartment:{self.department}")

student1=student("ahmed","finance")
student1.display()
