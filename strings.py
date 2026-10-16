my_string='hello word'
print(my_string)
print(type(my_string))
print(len(my_string))
#spillitting
s=my_string[0:6]
print(s)
s1=my_string[-9:-5]
print(s1)
s2=my_string[-1:]
print(s2)
print(my_string.upper())
print(my_string.lower())
print(my_string.title())
print(my_string.capitalize())
sentence='cold coffee'
print(sentence.replace( "cold","hot"))
#spilt
data="red|green|blue"
print(data.split(","))
#strip
method="  hii gurls "
print(method.strip())
#find(sub string not find =-1 display,find the index  position of the text)
text="hello world python"
print(text.find("world"))
#count
print(text.count("h"))
#check (if the string is start with the given characters)
print(text.startswith("he"))
print(text.endswith("an"))
#alpha(check the text are aplhabetics if not including space special character)
print(text.isalpha())

#f-string(used to print two different data types)
num1 =10
num2 =20
print(num1+num2)

num1 =10
num2 ='apple'
add =f"{num1}+{num2}"
print(add)
#input type
num =int(input("enter your number"))
num3=int(input("enter num3"))
add1 =num+num3
print(add1)
num4 =input("enter the number")
num5 =input("enter the number")
add2 =num4+num5
print(add2)
