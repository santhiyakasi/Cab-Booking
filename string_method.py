# __str__
class students:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def __str__(self):
        return f"{self.name} is {self.age} years old"
s1=students("ragavi",21)
print(s1)