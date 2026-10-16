# class ATM:
#     def __init__(self):
#         self.__name ="sandhiya"
#         self.pin = 2323
#     def modify_pin(self,old_pin):
#         if self.pin ==old_pin:
#             new_pin =int(input("enter the new pin "))
#             self.pin = new_pin
#             print("your pin is changed")
#         else:
#             print("incorrect pin")
#     def get_pin(self):
#         return self.pin
#
# PIN = ATM()
# new =int(input("enter the old pin "))
# PIN.modify_pin(new)
# print(PIN.get_pin())
#
#setter method
from variabels import name


# class Employee:
#     def __init__(self,name):
#         self.__designation ="software developer"
#         self.name = name
#     def set_promote(self,new_designation):
#         self.__designation = new_designation
#         print("promotion approved")
#     def get_promotion(self):
#         return self.__designation
# E =Employee("udhay")
# E.set_promote("junior developer")
# E.get_promotion()
# print(E.get_promotion())

class Phone:
    def __init__(self,number):
        self.number = number
    def set_change(self,new_number):
        self.number = new_number
        print("number changed")
    def get_change(self):
        return self.number
P =Phone("oppo") 
P.set_change(9566745119)
P.get_change()
print(P.get_change())



