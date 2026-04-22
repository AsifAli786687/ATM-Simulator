from utils import state

def statement():
    print("Whole statement of your account.")
    for key,value in state.items():
        print(key,value)