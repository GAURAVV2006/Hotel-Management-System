name=input("Enter your name:")
print(f"Hey {name}, Welcome!! Thank You for choosing our Hotel Management System\n")
class Room:
    acrate=999
    acperson=250
    nonrate=799
    nonperson=150
    while True:
        dict={1:"AC Room",2:"Non-AC Room"}
        choose=int(input("Which type of room you want AC or Non AC(For AC enter number (1) and for Non-AC Enter number (2):"))
        if choose==1:
            roomtype="AC Room"
            
            print("You have selected the option of AC Room\n")
            print("AC Room Rate = 999 (per day)")
            days=int(input("For how many days do you want to stay in Hotel:"))
            stay_cost = days *acrate
            print("Stay Cost for AC Room = ₹", stay_cost)
            
            print("Per Person rate= 250")
            person=int(input("For how many perons do you want to book room"))
            totalperson=person*acperson
            print("Total Persons Cost for AC Room = ₹", totalperson,"\n")
            
            break
        
        elif choose==2:
            roomtype="Non-AC Room"
            
            print ("You have selected the option Non-AC Room\n")
            
            print("Non-AC Room Rate = ₹799 (per day)")
            days1=int(input("For how many days do you want to stay in Hotel:"))
            stay_cost= days*nonrate
            print("Stay Cost for Non-AC Room = ₹", stay_cost,"\n")

            print("Per Person rate= 150")
            person=int(input("For how many perons do you want to book room"))
            totalperson=person*nonperson
            print("Total Persons Cost for Non-AC Room = ₹", totalperson,"\n")
            
            break
        
        else:
            print("Your typed input is not valid please type (1) for AC Room or (2) for AC Room\n")

class Customer_details:
    
    print("Please Enter your basic details")
    Name=input("Full Name:")
    Contactno=int(input("Contact no.:"))
    email=input("Email Address:")
    addharno=int(input("Addhar no.:"))
    print("\n")

    amount=Room.stay_cost+Room.totalperson
    tax=amount*0.15

    print("RECEIPT")
    print("Name:",Name)    
    print("Contact no.:",Contactno)
    print("Email Address:",email)
    print("Addhar no.:",addharno)
    print("Room Type:",Room.roomtype)
    print("Stay Cost= ₹", Room.stay_cost)
    print("Total Persons Cost  = ₹",Room. totalperson)
    print("Amount:",amount)
    print("Tax:",tax)
    print("TOTAL BILL:",amount+tax)


