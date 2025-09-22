import random
def play_game():
    while True:
        print("this is a number game!!.Are you ready to play:(y/n)")
        attempt_made = []
        option = input("y/n: ")
        if option.lower() =="y":
            guess = int(input("guess a number within the range of 1-50: "))
            secret = random.randint(1,50)
            x = attempt_made.append(guess)
            if guess == secret:
                print("you win!!")
                print(len(attempt_made))
            elif guess < 1 or guess > 50:
                print("Enter a number within the range of 50!! ")
            else:
                print("you lose!!")
                print(len(attempt_made))
        elif option == "n":
            print ("do you want to restart or exit")
            ans = input("restart/exit: (y/n):")
            if ans == "y":
                play()
                
            elif ans == "n":
                print("Goodbye!!")
                break
        else:
            print("enter (y/n)")
            continue
play_game()

          
          
          
# import random
# def play_game():
#     print("this is a number game!!.Are you ready to play:(y/n)")
#     option = input("y/n: ").lower()
#     while True:
#         attempt_made = []
#         def play():
#                 guess = int(input("guess a number within the range of 1-50: "))
#                 x = attempt_made.append(guess)
#                 secret = random.randint(1,50)
#                 if guess == secret:
#                     print("you win!!")
#                     print(len(attempt_made))
#                 elif guess < 1 or guess > 50:
#                     print("Enter a number within the range of 50!! ")
#                 else:
#                     print(len(attempt_))
#                     print("you lose!!")
                    
#         if option =="y":
#             play()
#         elif option == "n":
#             print ("do you want to restart or exit")
#             ans = input("restart/exit: (y/n):")
#             if ans == "y":
#                 play()
#             elif ans == "n":
#                 print("Goodbye!!")
#         else:
#             print("enter (y/n)")
#             break
# play_game()
        
        