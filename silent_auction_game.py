import os
print("welcome to the silent auction!!!")
choice='y'
dict={}
while choice=='y' or choice=='Y':
    name=input("enter your name: ")
    amount=int(input("enter the amount: "))
    dict[name]=amount
    choice=input("Are there any bidders to bid(y/Y): ")
    os.system('cls')
max=0
winner=''
for key,value in dict.items():
    if value>max:
        max=value
    if dict[key]==max:
        winner+=key
print(f"the aution challenge winner is {winner} who bids {max}")

    

