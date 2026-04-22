from utils import state
import utils


def withdraw():
    am=float(input("Enter the amount to withdraw:"))

    if utils.bal>=am:
        print(am,"Withdrawl completed.")
        utils.bal=utils.bal-am
        print("Now Available balance:",utils.bal)
        j=len(state)+1
        state[j]="withdraw",am
    else:
        print("Insufficiant balance....")
