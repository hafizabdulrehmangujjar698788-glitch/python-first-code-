def welcome():
    print("==============================")
    print("\033[93mWelcome To MyGame!\033[0m")
    print("==============================")
    print("Let's play!")
welcome()    
 
def check_guess(secret,guess):
    if guess == secret:
        print("\033[92mCorrect Guess!\033[0m")
    else:
        print("\033[91mWrong Guess!\033[0m")
          
def get_guess():
    num=int(input("Enter your Guess :"))    
    return num 
 
def play_game():
    secret=7
    while True:
        guess=get_guess()
        
        check_guess(secret,guess)
        
        if guess == secret :
            break
play_game()        