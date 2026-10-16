class Parents:
    def assets(self):
        print("they have asset")
    def land(self):
        print("they have land")
class Child1(Parents):
    def phone(self):
        print("have phone")
    def bike(self):
        print("have bike")
C = Child1()
C.assets()
C.land()
C.phone()
C.bike()
#multiple inheritance more than one parents one child
class  Camera:
    def taking(self):
        print("photos")
class Telephone:
    def calling(self):
        print("call")
class Android(Camera,Telephone):
    def internet(self):
        print("using internet")
A= Android()
A.internet()
A.calling()
A.taking()
#hierarical inheritance
class Authenticate:
    def login(self):
        print("login success")
    def logout(self):
        print("logout success")
class Seller(Authenticate):
    def selling(self):
        print("selling success")
class Users(Authenticate):
    def customers(self):
        print("purchasing products")
S= Seller()
S.login()
S.selling()
D=Users()
D.logout()
D.customers()

#realtime example
class Product:
    def __init__(self,product_id,name,price):
        self.product_id = product_id
        self.name = name
        self.price = price
    def product_details(self):
        print(f"product_id:{self.product_id}")
        print(f"product_name:{self.name}")
        print(f"product_price:{self.price}")
class Laptop(Product):
    def __init__(self,product_id,name,price,processor):
        super().__init__(product_id,name,price)
        self.processor = processor

    def phone_details(self):
        print(f"phone_id:{self.product_id}")
        print(f"processor_name:{self.processor}")
        print(f"product_price:{self.price}")
        print(f"processor_details:{self.processor}")
#object creation
l = Laptop(101,"hp",40000,16)
l.product_details()
l.phone_details()

#inheritance
class BankAccount:
    def __init__(self,acc_no,acc_holder,balance):
        self.acc_no = acc_no
        self.acc_holder = acc_holder
        self.balance = balance
    def deposit(self,amount):
        self.balance += amount
        print(f"your deposit rs{amount} and balance is {self.balance}")
    def withdraw(self,amount):
       if self.balance >= amount:
           self.balance -= amount
           print(f"{amount}withdraw successfully and your balance is {self.balance}")
       else:
           print("insufficient fund")
class SavingAccount(BankAccount):
    def __init__(self,acc_no,acc_holder,balance,interest_rate):
        super().__init__(acc_no,acc_holder,balance)
        self.interest_rate = interest_rate
    def calculate_interest(self):
        interest = self.balance* self.interest_rate / 100
        self.balance += interest
        print(f"rs{interest} added to your account")
class CurrentAccount(BankAccount):
    def __init__(self,acc_no,acc_holder,balance,overdraft):
        super().__init__(acc_no,acc_holder,balance)
        self.overdraft = overdraft
    def withdraw(self,amount):
        if self.balance+ self.overdraft >= amount:
            self.overdraft -= amount
            print(f"withdraw successfully ")
        else:
            print("insufficient fund")
s= SavingAccount(101,"sandhiya",40000,16)
s.deposit(2000)
s.withdraw(1000)
s.calculate_interest()
c=CurrentAccount(101,"sandhiya",40000,16)
c.deposit(1000)
c.withdraw(100)





