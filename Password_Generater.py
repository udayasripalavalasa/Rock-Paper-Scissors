import random

letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
           'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z',
           'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
           'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

symbols = ['!', '@', '#', '$', '%', '(', ')', '*', '+']

print("Welcome to Password Generator!")

no_letters = int(input("How many letters do you want?\n"))
no_symbols = int(input("How many symbols do you want?\n"))
no_numbers = int(input("How many numbers do you want?\n"))

password = []

for i in range(no_letters):
    password += random.choice(letters)

for i in range(no_symbols):
    password += random.choice(symbols)

for i in range(no_numbers):
    password += random.choice(numbers)

random.shuffle(password)

final_password = ""

for ch in password:
    final_password += ch

print("Your password is:", final_password)