#


#while loop
#while condition(true):
#block of code
# x = 1
# while x<15:
#     x+=1
#     print(x)
#     if x==8:
#         break
#
# y =1
# while y<12:
#     y+=1
#     print(y)
#     if y==6:
#       continue
#
# #whileloop
# correct_pin= 2326
# attempt = 0
# while attempt <3:
#     pin = int(input("enter pin"))
#     if pin==correct_pin:
#         print("login successfully")
#         break
#     else:
#         print("wrong pin")
#     attempt+=1
#
# balance= 4000
# correct_pin =2326
# attempt = 0
# while attempt <3:
#     pin = int(input("enter pin"))
#
#     if pin==correct_pin:
#         print("amt",balance)
#         break
#
#     else:
#           print("wrong pin")
#     attempt+=1

#match
status= int(input("enter a status"))
match status:
    case 200:
        print ("success")
    case 400:
        print("page not found")
    case 500:
        print("server error")
    case _:
        print("invalid input")


#match
operators = input("enter operators(+,-,*,/)")
x = int(input("enter the number"))
y = int(input("enter the number"))
match operators:
    case "+" :
        print(x+y)
    case "-" :
        print(x-y)
    case "*":
        print(x*y)
    case "/" :
        print(x/y)


