import random

def play_game():
    choices = ['rock', 'paper', 'scissors']
    
    print("🪨  📄 ✂️  Welcome to Rock, Paper, Scissors! 🪨  📄 ✂️")
    print("Type 'rock', 'paper', or 'scissors' to play. Type 'quit' to exit.\n")
    
    # Infinite loop to keep the game running until the user wants to quit
    while True:
        # Take user input, strip extra spaces, and convert to lowercase
        player_move = input("Your move: ").strip().lower()
        
        if player_move == 'quit':
            print("\nThanks for playing! Goodbye! 👋")
            break  # Exits the loop and ends the program
            
        # Validate the user's input
        if player_move not in choices:
            print("❌ Invalid choice! Please type rock, paper, or scissors.\n")
            continue  # Skips the rest of the loop and asks again
            
        # Computer randomly selects a move directly from the list
        computer_move = random.choice(choices)
        print(f"🤖 Computer chose: {computer_move}")
        
        # Determine the winner using decision-making logic
        if player_move == computer_move:
            print("🤝 It's a tie!\n")
        elif (
            (player_move == 'rock' and computer_move == 'scissors') or
            (player_move == 'paper' and computer_move == 'rock') or
            (player_move == 'scissors' and computer_move == 'paper')
        ):
            print("🎉 You win!\n")
        else:
            print("😢 Computer wins!\n")

# Start the game loop
if __name__ == "__main__":
    play_game()
