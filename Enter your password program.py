#!/usr/bin/env python3
# Created by: Mignonne Gihozo
# Created on: 2026-12-03
# This program asks the user to create a password and then checks
# if they enter the correct password.


def main():
    # Display initial greeting
    print("Welcome to Mignonne's password program\n")

    # Ask the user to set their password first
    while True:
        try:
            password = int(input("Create a 4-digit number password: "))
            break
        except ValueError:
            print("Invalid input. Please enter numbers only.\n")

    print("\nPassword saved!\n")

    # Loop until the user enters the correct password
    while True:
        try:
            # Input
            user_input = int(input("Enter your password: "))

            # Process and output
            if user_input == password:
                print("Password is correct!")
                break
            else:
                print("Password is incorrect, please try again.\n")
        except ValueError:
            print("Invalid input. Please enter a valid integer.\n")

    print("Thank you for using the password checker.")


if __name__ == "__main__":
    main()
