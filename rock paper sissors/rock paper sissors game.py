import random

# ASCII art for choices
rock = """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""

paper = """
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""

scissors = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""

choices = [rock, paper, scissors]

# Ask user input
user_input = input("What do you choose? 0 for Rock, 1 for Paper, 2 for Scissors.\n")

# 1) Validate digits
if not user_input.isdigit():
    print("You typed an invalid number. You lose!")
else:
    user_choice = int(user_input)

    # 2) Validate range
    if user_choice < 0 or user_choice > 2:
        print("You typed an invalid number. You lose!")
    else:
        # 3) Play the game
        computer_choice = random.randint(0, 2)

        print("\nYou chose:")
        print(choices[user_choice])

        print("Computer chose:")
        print(choices[computer_choice])

        # 4) Decide winner
        if user_choice == computer_choice:
            print("It's a draw!")
        elif (user_choice == 0 and computer_choice == 2) or \
             (user_choice == 1 and computer_choice == 0) or \
             (user_choice == 2 and computer_choice == 1):
            print("You win!")
        else:
            print("Computer wins!")