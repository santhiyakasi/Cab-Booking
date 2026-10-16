# cab booking
booking={"TNA0642":{"car name":"kia","status":"Available",},"TNA0654":{"car name":"Hyundai","status":"Available"},"TN0663":{"car name":"Maruti","status":"Available"},"TNA0672":{"car name":"Mahindra","status":"Available"}}
Charge=15
def calculate_charge(distance):
    return(distance * Charge)

def Cab_booking():
    car_no=(input("Enter car number :"))
    if car_no in booking:
        if booking[car_no]["status"] == "Booked":
            print("This car is already booked!")
            return

        print("****Cab Booking****")
        name = input("customer name :")
        phone = int(input(" Enter phone number :"))
        pickup = input(" Enter pickup place :")
        drop = input(" Enter drop place :")
        distance=int(input("Enter distance (km) :"))
        if distance<=0:
            print("distance must be greater than 0")

        travel_cost = calculate_charge(distance)
        if distance>=100:
            travel_cost =travel_cost*0.90
            print("10% discount is applied.")
            booking[car_no]["name"] = name
            booking[car_no]["phone"] = phone
            booking[car_no]["pickup"] = pickup
            booking[car_no]["drop"] = drop
            booking[car_no]["travel_cost"] = travel_cost
            booking[car_no]["distance"] = distance
            booking[car_no]["status"] = "Booked"
            print("Cab booked successfully")
        # else:
        #     print("car number not found")
def view_booking():
    car_no=input("Enter car number :")
    if car_no in booking:
        details=booking[car_no]
        print("Booking details")
        print("car no:",car_no)
        print("car Name:", details["car name"])
        print("Status:", details["status"])
        if details["status"] == "Booked":
            print("Customer Name:", details["name"])
            print("Pickup:", details["pickup"])
            print("Drop:", details["drop"])
            print("distance:", details["distance"])
            print("Travel Cost:", details["travel_cost"])
    else:
         print("No booking")

def cancel_booking():
    car_no = input("Enter car number to cancel booking: ")
    if car_no in booking:
        if booking[car_no]["status"] == "Booked":
            choice = input("Do you want to cancel booking?(y/n): ").lower().strip()
            if choice == "y":
                booking[car_no]["status"] = "Available"
                booking[car_no].pop("name", None)
                booking[car_no].pop("phone", None)
                booking[car_no].pop("pickup", None)
                booking[car_no].pop("drop", None)
                booking[car_no].pop("travel_cost", None)
            elif choice=="n":
                     print("Booking not canclled")
            else:
                print("No booking Available")

def main():
    while True:
        print("Welcome to cab booking system")
        print("1.Cab booking")
        print("2.View booking")
        print("3.Cancel booking")
        print("4.Exit")
        choice=int(input("Enter your choice:"))
        if choice==1:
            Cab_booking()
        elif choice==2:
             view_booking()
        elif choice==3:
            cancel_booking()
        elif choice==4:
            print("Thank you ! Visit Again")
            break
        else:
            print("invalid choice.try again")

main()

