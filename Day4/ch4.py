while True:
    userInp=input("Enter a positive number: ")
    if userInp.isnumeric():
        number=int(userInp)
        if number > 0:
            break
    print("Invalid input; try again!")
print("You entered a valid positive number: ", number)