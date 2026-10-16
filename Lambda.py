# lambda
add = lambda a,b:a*b
print(add(1,2))
#user define function
def add(a,b):
    c=a+b
    print(c)
add(3,2)
# lambda
square =lambda Y: Y*Y
print(square(3))
# sort
student =[("thiru",23),("sandy",21),("ragavi",21)]
sorted_student = sorted(student ,key=lambda num:num[0])
print(sorted_student)
