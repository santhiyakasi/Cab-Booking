# #max()#
# my_list=[1,2,3,4,5,6,3,7,8]
# print(max(my_list))
# #remove
# a=["abi","dhanu","ramya","gowsi","bakiya"]
# print(a)
# a.remove("abi")
# print(a)
# #add
# a.append("monisha")
# print(a)
# #print 2nd name
# list1=["nandhini","yamuna","padma","harini","sri"]
# print(list1[1])
# list1.sort()
# print(list1)
#
# #tuple
# t=(1,2,3,'thiru','raja',4,2)
# print(type(t))
# print(t[3])
# print(t.count(4))
# t2=(8,5,9)
# tem=list(t2)
# print(tem)
#
# #set
# s={'sandy','ragavi','dharshini'}
# print(s)
# s.add('madhu')
# print(s)
# s.remove('madhu')
# print(s)
#
# #dic
# stu={
#     "name":"sandhiya",
#     "age":21,
#     "course":"python",}
# print(stu)
# print(stu.keys())
# print(stu.values())
# stu.update({"email":"sandy@gmail.com"})
# print("after update",stu)

# class Foodies:
#     def __init__(self,food_name,price,quantity):
#         self.food_name=food_name
#         self.price=price
#         self.quantity=quantity
#     def calculate_total_bill(self):
#       bill= self.price*self.quantity
#     def final_bill(self,price,quantity,bill):
#         if quantity >=5:
#             print("10% discount"+"rs40",bill)
#         else:
#             print(f"delivery charge rs{40}"+bill)


class Emailnotification:
    def send(self,message):
        print(f"{message} send in emailnotification")
class SMSnotification:
    def send(self,message):
        print(f"{message} send in smsnotification")
class Whatsappnotification:
    def send(self,message):
        print(f"{message} send in whatsappnotification")
class Notification:
    def notify(self,notification,message):
        notification.send(message)
S=SMSnotification()
W=Whatsappnotification()
E=Emailnotification()
N=Notification()
N.notify(S,"Welcome to pycharm")
N.notify(E,"Welcome to pycharm")
N.notify(W,"Welcome to pycharm")


 