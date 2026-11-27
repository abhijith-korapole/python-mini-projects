print("welcome to the tip calculator!")
total_bill = float(input("what was the total bill?"))
total_tip = int(input("what percentage tip would you like to give? 10 12 15"  )) 
people = int(input("how many people to split the bill?"))
total_tip_percentage = total_tip / 100
total_tip = total_bill * total_tip_percentage
total_bill = total_bill + total_tip
bill_per_person = total_bill / people
final_amount = round(bill_per_person, 2)
print(f"each person should pay:${final_amount}")