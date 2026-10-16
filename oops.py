#class-keyword classname-:
class Students:
    def student_details(self,roll_no,name,domain):
        print(f"student roll number is{roll_no} and name is {name} and domain is {domain}")
    x=10
#object creation
S = Students()
S.student_details(1,"sandhiya","python")
print(S.x)
#class
# class Employee:
#     def __init__(self,name,saraly):
#         self.name = name
#         self.salary= salary
#     def employee_salar(self,new_salary):
#         self.salary = new_salary
#         print(self.salary)
# E= Employee("sam",20000)
# E.employee_salary(24000)
class Bank:
    def __init__(self,acc_no,name,balance):
        self.acc_no= acc_no
        self.name =name
        self.balance = balance
        print(f"the account holder is {self.name}and account number is{self.acc_no}")
    def deposite(self,amount):
        self.balance += amount
        print(f"your deposited amount is{amount}and your total balance is {self.balance}")
    def withdraw(self,amount):
       if self.balance>= amount:
           self.balance -= amount
           print(f"your withdraw rs{amount}and your balance is{self.balance}")
       else:
           print("insufficient balance")
Ragavi =Bank(1,"Ragavi",5000)
Ragavi.deposite(2000)
Ragavi.withdraw(1000)

class Product:
    def __init__(self,product_name,price):
        self.product_name =product_name
        self.price = price
    def show_details(self):
        print(f"product name: {self.product_name}")
        print(f"product price:{self.price}")
class Customer:
    def __init__(self,customer_name):
        self.customer_name = customer_name
    def place_order(self,products):
        print(f"{self.customer_name} order placed {products} successfully")
list1= ["phone","bluetooth","headphone","laptop"]
d=Product(list1,2000)
d.show_details()
c= Customer("sandhiya")
c.place_order("bluetooth")






