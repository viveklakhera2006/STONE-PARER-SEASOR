
import random

def get_computer_choice():
    choices = ["stone", "paper", "scissors"]
    return random.choice(choices)

def check_winner(player, computer):
    if player == computer:
        return "draw"
    elif (player == "stone"    and computer == "scissors") or \
         (player == "paper"    and computer == "stone")    or \
         (player == "scissors" and computer == "paper"):
        return "win"
    else:
        return "lose"

def play_game():
    print("=" * 35)
    print("   STONE  PAPER  SCISSORS GAME")
    print("=" * 35)

    player_score    = 0
    computer_score  = 0
    round_number    = 0

    while True:
        print("\nChoose your move:")
        print("  1. Stone")
        print("  2. Paper")
        print("  3. Scissors")
        print("  4. Quit")

        choice = input("\nEnter your choice (1/2/3/4): ").strip()

        if choice == "4":
            print("\n--- FINAL SCORES ---")
            print(f"You    : {player_score}")
            print(f"Computer: {computer_score}")
            print("Thanks for playing! Goodbye!")
            break

        moves = {"1": "stone", "2": "paper", "3": "scissors"}

        if choice not in moves:
            print("Invalid choice! Please enter 1, 2, 3, or 4.")
            continue

        player_move   = moves[choice]
        computer_move = get_computer_choice()
        round_number += 1

        print(f"\n--- Round {round_number} ---")
        print(f"You chose    : {player_move.upper()}")
        print(f"Computer chose: {computer_move.upper()}")

        result = check_winner(player_move, computer_move)

        if result == "win":
            player_score += 1
            print("Result: YOU WIN this round!")
        elif result == "lose":
            computer_score += 1
            print("Result: COMPUTER WINS this round!")
        else:
            print("Result: IT'S A DRAW!")

        print(f"\nScore => You: {player_score}  |  Computer: {computer_score}")

play_game()