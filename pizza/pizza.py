print("welcome to python pizza!")
size =input("what pizza size do you want to eat? small for S medium for M and large for L ? ")
pepperoni =input("do you want to add pepperoni in your pizza? ")
extra_cheeze = input("do you want extra cheeze in your pizza? ")
bill = 0
if size == "S":
      bill = 15
elif size == "M":
    bill = 20
elif size == "L":
    bill = 30

if pepperoni == "Y":
 bill += 3
if extra_cheeze == "Y":
  bill += 4
print(f"your total bill is ${bill}")