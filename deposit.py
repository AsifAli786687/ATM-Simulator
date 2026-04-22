from utils import state
import utils 

def deposit():
    amt=float(input("Enter the amount to deposit:"))
    if amt>0:
        utils.bal=amt+utils.bal
        print(amt,"Credited in your account.")
        print("Current balance:",utils.bal)
        i=len(state)+1
        state[i]="deposit",amt
        
