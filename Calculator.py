# -------------------------------
# Project 1 : Simple Calculator
# Author    : Muhammad Saeed
# Internship: Syntecxhub - Python Programming Internship
# Description: A command-line calculator supporting +, -, *, /
# -------------------------------

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return " Error : Cannot divide by zero! "
    return a / b

def calculator():
    while True:
        print(" Simple Calculator ")
        print(" 1. Add ")
        print(" 2. Subtract ")
        print(" 3. Multiply ")
        print(" 4. Divide ")
        print(" 5. Clear ")
        print(" 6. Exit ")

        choice = input(" Choose an option b/w 1-6 : ")

        if choice == "6":
            print(" Exiting ... ")
            break

        if choice == "5":
            print(" Calculator cleared! Start again. ")
            continue

        try:
            num1 = float(input(" Enter first number : "))
            num2 = float(input(" Enter second number : "))
        except ValueError:
            print(" Invalid input! Please enter valid numbers. ")
            continue

        if choice == "1":
            print(" Result : ", add(num1, num2))
        elif choice == "2":
            print(" Result : ", subtract(num1, num2))
        elif choice == "3":
            print(" Result : ", multiply(num1, num2))
        elif choice == "4":
            print(" Result : ", divide(num1, num2))
        else:
            print("Invalid option! Try again.")

# Run the calculator
calculator()
