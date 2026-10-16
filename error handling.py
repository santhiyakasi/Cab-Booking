# users ={"admin":1234,"sandhy":9698,"guest":3435}
# def login():
#     try:
#         username=input("enter ur username")
#         passward = int(input("enter ur password"))
#         if username not in users:
#             raise ValueError("Invalid Username")
#         if users[username]!= passward:
#             raise ValueError("Invalid Password")
#     except ValueError as e:
#          print("Login failed:",e)
#     else:
#         print("Login Successful")
#     finally:
#         print("Aunthenticated completed")
#
# login()

# def checkout():
#     try:
#         cart_total = 6000
#         payment = int(input("Enter a payment amount"))
#         if payment <0:
#             raise ValueError("Payment cannot be negative")
#         elif payment < cart_total:
#             raise ValueError("insufficient payment kindly pay full amount")
#         elif payment>=10000:
#             raise ValueError("payment limit is exceeded")
#     except ValueError as i:
#         print ("Error:",i)
#     else:
#         change = payment - cart_total
#         print(f"payment completed successfully change  returned${change}")
#     finally:
#         print("Thank you for shopping")
#
# checkout()

def atm_withdraw():
    try:
        acc_balance= 5000
        withdraw_amount = int(input("Enter a withdrawal amount"))
        if withdraw_amount >acc_balance:
            raise ValueError("insufficient balance")
        if withdraw_amount <=0:
            raise ValueError("invalid amount,must be greater than 0")
    except ValueError as j:
             print ("Error:",j)
    else:
        balance_amt = acc_balance - withdraw_amount
        print(f"the amount is withdrawal successfully and the balance is ${balance_amt}")
    finally:
        print("Thank you for using our ATM service")
atm_withdraw()