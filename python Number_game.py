import random

def play_game():
    print("Welcome to the Number Guessing Game!")

    while True:
        option = input("Are you ready to play? (y/n): ").lower()
        
        if option == "y":
            secret = random.randint(1, 50)
            while True:
                try:
                    guess = int(input("Guess a number between 1 and 50: "))
                except ValueError:
                    print("Please enter a valid number.")
                    continue
                
                if guess < 1 or guess > 50:
                    print("Enter a number within the range 1–50!")
                elif guess == secret:
                    print("You win!!")
                    break
                else:
                    print("Wrong guess, try again!")
        
        elif option == "n":
            ans = input("Do you want to restart or exit? (restart/exit): ").lower()
            if ans == "restart":
                continue
            elif ans == "exit":
                print("Goodbye!!")
                break
            else:
                print("Invalid choice, please type restart or exit.")
        
        else:
            print("Please enter y or n.")

# Run the game
play_game()
