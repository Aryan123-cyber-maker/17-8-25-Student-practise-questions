class Student:
    School = "Green High School"

    def __init__(self,name,roll_no):
        self.name = name
        self.roll_no = roll_no

    def __str__(self):
        return f"Student name is {self.name}  and has a roll number of {self.roll_no}" 
    


s1 = Student("Aryan", 101)
s2 = Student("Riya", 102)
print(s1)
print(s2)
