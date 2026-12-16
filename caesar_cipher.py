choice = 'y'

while choice == 'y' or choice == 'Y':
    ed = input("Do you want to encrypt or decrypt a msg (write in lowercase): ")
    msg = input("Enter a msg: ")
    shift = int(input("Enter a shift number: "))
    string = ""

    if ed == "encrypt":
        for m in msg:
            num = ord(m) + shift
            message = chr(num)
            string += message
        print(string)

    elif ed == "decrypt":
        for m in msg:
            num = ord(m) - shift
            message = chr(num)
            string += message
        print(string)

    choice = input("Do you want to continue to encrypt or decrypt a msg (y/Y): ")