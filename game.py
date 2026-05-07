"""
Number Guessing Game
A simple interactive game where the player tries to guess a random number
"""

import random

def play_game():
    """Main game loop"""
    print("=" * 50)
    print("Welcome to the Number Guessing Game!")
    print("=" * 50)
    
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 7
    guessed = False
    
    print(f"\nI'm thinking of a number between 1 and 100.")
    print(f"You have {max_attempts} attempts to guess it!\n")
    
    while attempts < max_attempts and not guessed:
        try:
            guess = int(input(f"Attempt {attempts + 1}/{max_attempts} - Enter your guess: "))
            
            if guess < 1 or guess > 100:
                print("❌ Please enter a number between 1 and 100.")
                continue
            
            attempts += 1
            
            if guess == secret_number:
                guessed = True
                print(f"\n🎉 Congratulations! You guessed the number {secret_number} in {attempts} attempts!")
                
                # Calculate score
                score = max(0, (max_attempts - attempts + 1) * 10)
                print(f"Your score: {score} points")
                
            elif guess < secret_number:
                remaining = max_attempts - attempts
                print(f"📈 The number is higher! ({remaining} attempts left)")
                
            else:
                remaining = max_attempts - attempts
                print(f"📉 The number is lower! ({remaining} attempts left)")
        
        except ValueError:
            print("❌ Invalid input! Please enter a valid number.")
    
    if not guessed:
        print(f"\n😔 Game Over! The number was {secret_number}.")
        print("Better luck next time!")
    
    print("\n" + "=" * 50)

def main():
    """Main function to handle game sessions"""
    while True:
        play_game()
        
        play_again = input("\nDo you want to play again? (yes/no): ").lower().strip()
        if play_again not in ['yes', 'y']:
            print("\n👋 Thanks for playing! Goodbye!")
            break

if __name__ == "__main__":
    main()
