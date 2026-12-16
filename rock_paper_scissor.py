import random
user_choice=input("enter your choice(rock,scissor,paper): ")
computer=['rock','paper','scissor']
computer_choice=random.choice(computer)
print(computer_choice)
if user_choice=='paper' and computer_choice=='scissor' or user_choice=='rock' and computer_choice=='paper' or user_choice=='rock' and computer_choice=='scissor':
    print("Computer wins.Better luck next time")
elif(user_choice==computer_choice):
    print("Match draw")
else:
    print("User wins")
      

