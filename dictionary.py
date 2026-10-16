# create dictionary
student={
    "name":"sandhiya",
    "age":21,
    "city":" theni",
}
print(student)
print(type(student))

#1.get()
print(student.get("age"))
print(student.get("email"))

#2.keys()
print( student.keys())

#3.values()
print(student.values())

#4.items()
print(student.items())

#5.update()
student.update({"email":"sandhi262005@gmail.com","city":"Madurai","dob":"june 2"})
print("after update",student)

#6.pop
student.pop("city")
print("after pop",student)

#7.popitem()
student.popitem( )
print("after popitem",student)

#8.clear()
