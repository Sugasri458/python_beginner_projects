import random
letters=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers=['0','1','2','3','4','5','6','7','8','9']
special_characters=['!','@','#','$','%','^','&','*','(',')','{','}','[',']','?']
print("Welcome to the password generator!!!")
a=int(input("enter how many letters do you want: "))
b=int(input("enter how many numbers do you want: "))
c=int(input("enter how many special characters do you want: "))
Password=[]
for l in range(a):
     letter=random.choice(letters)
     #print(letter)
     Password.append(letter)
for i in range(b):
      number=random.choice(numbers)
      #print(number)
      Password.append(number)
for j in range(c):
      special=random.choice(special_characters)
      #print(special)
      Password.append(special)
random.shuffle(Password)
TRICKY_PASSWORD=''.join(Password)
print(f"The password of your phone is {TRICKY_PASSWORD}")
