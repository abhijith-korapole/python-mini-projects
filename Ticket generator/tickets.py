print("welcome to the roller coaster!!")
height = int(input("what is your height in cm?"))
if height >= 120:
    print('hello!!')    
    print("you can  ride the roller coaster")                            
    age = int(input("what is your age?"))
    bill = 0
    if age >=12 and age < 18:
        print("you have to pay $7")
        bill = 7
    elif age >= 18 and age < 19:
        print("you have to pay $10")
        bill = 10
    elif age >= 19 and age <= 40:
        print("you have to pay $15")
        bill = 15
    elif age >= 45 and age <=  55:
        print("dont worry you will be safe enjoy free ride!")
        bill = 0

    wants_photo = input("do you want to take a photo? y for yes and n for no pay extra $3 if yes")
    if wants_photo == "y":
        bill  += 3
    print(f"your final bill is ${bill}")

else: 
    print("you have to grow taller before you ride")