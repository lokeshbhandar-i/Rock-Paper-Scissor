# Rock Paper Scissor
import random
name=input("Enter the name of the player: ")
while True:
    Choice=["Rock","Paper","Scissor"]
    Choose=input("Choose one from (Rock, Paper or Scissor) Enter (exit) to quit ")
    Computer=random.choice(Choice)

    if Computer == Choose.title():
        print("It's a tie between computer and you")

    elif Choose.title() == "Rock":
        if Computer == "Paper":
            print("Computer Choose Paper")
            print("Computer Wins!")
        if Computer == "Scissor":
            print("Computer Choose Scissor")
            print(f"Congratulations you win {name}")

    elif Choose.title() == "Paper":
        if Computer == "Rock":
            print("Computer Choose Rock")
            print(f"Congratulations you win {name}")
        if Computer == "Scissor":
            print("Computer Choose Scissor")
            print("Computer Wins!")

    elif Choose.title() == "Scissor":
        if Computer == "Rock":
            print("Computer Choose Rock")
            print("Computer Wins!")
        if Computer == "Paper":
            print("Computer Choose Paper")
            print(f"Congratulations you win {name}")

    elif Choose.title() == "Exit":
        break

    else:
        print("I N V A L I D  C H O I C E")