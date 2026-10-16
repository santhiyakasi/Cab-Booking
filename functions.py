#built in function or pre-defiend function
a=[10,20,30,40,]
print(a)
len(a)
max(a)
min(a)
sum(a)
type(a)
#user-defiend function
def add(x,y): #def -keywadr,function-name,(parameters)
    x+=y
    print(x) #implementation
add(35,46) #arguments

# #odd or even
# def check_num(number):
#     if number% 2==0:
#         print("even")
#     else:
#         print("odd")
# check_num(45)
# check_num(66)
# check_num(50)

def login(username,passward):
    if username =="sandhiya" and passward ==1234:
        print("login success")
    else:
        print("login failed")
login("sandhiya",1234)
login("ragavi",2326)


def check_num(x):
    if x>1:
        for i in range(2,x):
            if x%i==0:
                print(" not prime")
                break
        else:
            print("prime")
    else :
        print("not prime")
check_num(7)
check_num(45)

def check(x):
    if x.upper() in "AEIOU" and x.lower() in "aeiou":
        print("vowel")
    else:
        print("not vowel")
check("b")
check("i")
