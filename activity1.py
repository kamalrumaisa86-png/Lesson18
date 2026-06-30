try:
    number = int(input("Enter a number: "))
    print("The numer entered is", number)
except ValueError as ex:
    print("Exception:", ex)    