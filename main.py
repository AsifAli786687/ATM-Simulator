from deposit import deposit

from statement import statement 

from withdraw import withdraw

from balance import balance

from utils import details

def atm():
    name=input("Enter your name:")
    pas=int(input("Enter your password of account:"))

    if name in details and pas in details.values():

            while True:

                print("1.check balance")
                print("\n2.deposit")
                print("\n3.Withdraw")
                print("\n4.Statement")
                print("\n5.Exit")

                choice = input("Enter choice:")

                if choice.isdigit():
                    choice=int(choice)
                    
                    if choice==1:
                        balance()

                    elif choice==2:
                        deposit()

                    elif choice==3:
                        withdraw()

                    elif choice==4:
                        statement()

                    elif choice==5:
                        print ("Thank You.....")
                        break

                    else:
                        print("Invalid Input.....")

                else:
                    print("Invalid Input.....")


atm()