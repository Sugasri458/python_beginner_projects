import sys
import os 

def calculator(a, b):
    op = input("Enter which operation do you want to do: ")

    if op == '+':
        c = a + b
    elif op == '-':
        c = a - b
    elif op == '*':
        c = a * b
    else:
        c = a // b
    print(c)
    choice = input(f"Do you want to do any operation with {c} (y/Y), For new operation press n. To exit press x: ")

    if choice == 'y' or choice == 'Y':
        num = int(input("Enter a number: "))
        calculator(c, num)

    elif choice == 'n' or choice == 'N':
        os.system('cls')
        number()
        calculator(a, b)
        

    elif choice == 'x' or choice == 'X':
        sys.exit()

    else:
        print("Enter valid choice")


def number():
    a = int(input("Enter first number: "))
    print("+\n-\n*\n/")
    b = int(input("Enter next number: "))
    calculator(a, b)
number()