# Exercise 2 Shopping Cart Program 
import os

def clear_screen():
	os.system('cls' if os.name == 'nt' else 'clear')

#then just type:
clear_screen()

print()		
item = input("What item would you like to buy?: ")
price = float(input("What is the price?: "))
quantity = int(input("How many would you like?: "))
total = price * quantity

clear_screen()
print()
print(f"You have bought {quantity} x {item}/s")
print(f"Your total is: {total}")

