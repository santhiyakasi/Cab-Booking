from abc import ABC,abstractmethod
# class for discount
class Discount(ABC):
    @abstractmethod
    def apply(self,price):
        pass
class NoDiscount(Discount):
    def apply(self,price):
        return price
class percentageDiscount(Discount):
    def __init__(self,percent):
        self.percent = percent
    def apply(self,price):
        return price -(price * self.percent/100)

class FixedAmountDiscount(Discount):
    def __init__(self,amount):
        self.amount = amount
    def apply(self,price):
        return price - self.amount if price>= self.amount else price

# product class (uses abstraction)
class Product:
    def __init__(self,name,price,discount:Discount):
        self.name =name
        self.price = price
        self.discount = discount

    def final_price(self):
        return self.discount.apply(self.price)

    def display(self):
        print(f"Product:{self.name}")
        print(f"Original Price:{self.price}")
        print(f"Discount:{self.final_price()}")

p1 =Product("watch",200,FixedAmountDiscount(10))
p1.display()
p1.final_price()

p2 =Product("cycle", 3000, FixedAmountDiscount(10))
p2.display()
p2.final_price()

from abc import ABC,abstractmethod
class Payroll(ABC):
    @abstractmethod
    def generate_salary(self):
        pass
class CompanyPayroll(Payroll):
    def __init__(self,name,basic_salary):
        self.name = name
        self.basic_salary = basic_salary
    def generate_salary(self):
        hra = self.basic_salary*0.20
        pf = self.basic_salary*0.12
        tax = self.basic_salary*0.10
        gross_salary =self.basic_salary + hra
        net_salary = gross_salary - pf -tax

        print("____Salary Slip____")
        print("Employee Name:",self.name)
        print("basic_salary:",self.basic_salary)
        print("HRA:",hra)
        print("pf Deduction:",pf)
        print("tax:",tax)
        print("gross_salary:",gross_salary)
        print("net_salary:",net_salary)
