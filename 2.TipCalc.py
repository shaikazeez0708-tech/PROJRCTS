print("Welcome to the tip calculator!")
bill = float(input("What was the total bill?\n$"))
tip = int(input("What percentage tip would you like to give? 10 12 15 \n "))
people = int(input("How many people to split the bill? \n "))
amount = (tip / 100) * bill
total = amount + bill
print(round(total , 2))
shared = total / people
print(round(shared , 2))
print(f" each person should pay ${shared}\n")
