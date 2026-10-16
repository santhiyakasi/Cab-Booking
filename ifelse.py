#logical operators
username = "sandy"
password = "2326"
if username =="sandy" and password =="2326":
    print("login successfully")
else:
    print("login failed")
pin = int(input("enter your password"))
if pin ==2326:
    print("pin is correct")
else:
    print("not correct")

age= int(input("enter your age"))
if age>18:
    print("eligible for vote")
else:
    print("not eligible for vote")

#nested if else
user = input("enter your name")
if user =="admin":
   pwd = input("enter your passward")
   if pwd =="1234":
       print("login successfully")
   else:
       print("incorrect password")
else:
     print("incorrect user")
#elif
tem = int(input("enter your tem"))
if tem <=25:
    print("too hot")
elif tem >=20:
    print("hot")
elif tem >=10:
    print("cold")
else:
    print("nothing")

