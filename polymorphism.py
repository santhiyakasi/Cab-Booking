#duck typing
class Vscode:
    def execute(self):
        print("code running in vscode")
class Pycharm:
    def execute(self):
        print("code running iv pycharm")
class  Common:
    def coding(self,ide):
        ide.execute()
#object creation
Vs=Vscode()
Py=Pycharm()
C=Common()
C.coding(Vs)
C.coding(Py)

#duck typing-class using duck type
class Creditcard:
    def payment(self,amount):
        print(f"your paid rs {amount} using credit card")
class Upi:
    def payment(self,amount):
        print(f"ypur paid rs {amount} using upi ")
class Paypal:
    def payment(self,amount):
        print(f"paypal paid rs {amount} using paypal ")
#common class
class Pay:
     def paid(self,platform,amount):
         platform.payment(amount)
#object creation
C= Creditcard()
U= Upi()
P = Paypal()
PP=Pay()
PP.paid(U,500)
PP.paid(P,400)
PP.paid(C,100)
#method using duck typing
def paying(platform,amount):
    platform.payment(amount)
paying(U,2000)

#*args-multiple arguments # overloaded
def add(*args):      #*args or *any name
    return sum(args)
print(add(1,2,3,45))
print(add(1,9,8,6,5,7))

#**kwargs
def student(**kwargs):
    for a,b in kwargs.items():
        print(f"{a}:{b}")
student(rollno= 20,name="sandhiya",age=21)




