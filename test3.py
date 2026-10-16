# # task6 notification
# class Emailnotification:
#     def send(self,message):
#         print(f"{message},the msg send in email")
# class SMSnotification:
#     def send(self,message):
#         print(f"{message},the msg send in sms")
# class Whatsappnotification:
#     def send(self,message):
#         print(f"{message},the msg send in whatsapp")
# class Notification:
#     def notify(self,notification,message):
#          notification.send(message)
# E=Emailnotification()
# S=SMSnotification()
# W=Whatsappnotification()
# N=Notification()
# N.notify(E,"hello")
# N.notify(S,"hello")
# N.notify(W,"hello")
#
# # Bank account system
# class Bank:
#     def __init__(self,acc_no,acc_name,balance):
#         self.acc_no = acc_no
#         self.acc_name = acc_name
#         self.balance = balance
#     def deposit(self,amount):
#         self.balance +=amount
#         print(f"your deposit rs{amount} and balance is {self.balance}")
#     def withdraw(self,amount):
#      if self.balance >= amount:
#          self.balance -=amount
#          print(f"your withdrawal {amount} and balance is {self.balance}")
#      else:
#          print("insufficient fund")
#     def balance(self,amount):
#       if self.balance >= amount:
#          print(f"your balance is {self.balance}")
#       else:
#           print("exit")
# B = Bank(101,"",100)
# B.deposit(1000)
# B.withdraw(500)
#
# x=int(input("enter your marks"))
# def calculate_grade(marks):
#     if marks >= 90:
#      print("A grade")
#      if marks >=80:
#          print("B grade")
#      if marks>=74:
#          print("C grade")
#      if marks >=49:
#          print("fail")
# calculate_grade(x)
#
# # 2
# class Employee_salary:
#     def __init__(self,emp_name,emp_no,salary):
#         self.emp_name = emp_name
#         self.emp_no = emp_no
#         self.salary = salary
#     def salary(self,amount):
#         if 50000 >= self.salary():
#             print("%5 bonus",+ amount)
#         else:
#             print("%2 bonus",+ amount)
#
#


