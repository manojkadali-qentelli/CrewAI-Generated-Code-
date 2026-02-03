import random

class RockPaperScissors:
    def __init__(self):
        self.user_wins = 0
        self.computer_wins = 0
        self.draws = 0
        self.choices = ['Rock', 'Paper', 'Scissors']

    def generate_computer_choice(self):
        return random.choice(self.choices)

    def determine_winner(self, user_choice, computer_choice):
        if user_choice == computer_choice:
            return 'Draw'
        if (user_choice == 'Rock' and computer_choice == 'Scissors') or \
           (user_choice == 'Scissors' and computer_choice == 'Paper') or \
           (user_choice == 'Paper' and computer_choice == 'Rock'):
            return 'Win'
        return 'Lose'

    def play_round(self):
        user_choice = input("Enter your choice (Rock/Paper/Scissors): ")
        while user_choice not in self.choices:
            user_choice = input("Invalid choice. Enter your choice (Rock/Paper/Scissors): ")
        computer_choice = self.generate_computer_choice()
        print(f"\nUser choice: {user_choice}")
        print(f"Computer choice: {computer_choice}")
        result = self.determine_winner(user_choice, computer_choice)
        if result == 'Win':
            self.user_wins += 1
            print("You win this round!")
        elif result == 'Lose':
            self.computer_wins += 1
            print("Computer wins this round!")
        else:
            self.draws += 1
            print("It's a draw!")
        print(f"\nCurrent score - User: {self.user_wins}, Computer: {self.computer_wins}, Draws: {self.draws}")

    def reset_game(self):
        self.user_wins = 0
        self.computer_wins = 0
        self.draws = 0
        print("Game reset. Scores are now 0.")

    def get_scores(self):
        return self.user_wins, self.computer_wins, self.draws

def main():
    game = RockPaperScissors()
    while True:
        print("\n1. Play a round")
        print("2. Reset game")
        print("3. Get current scores")
        print("4. Quit")
        choice = input("Enter your choice: ")
        if choice == '1':
            game.play_round()
        elif choice == '2':
            game.reset_game()
        elif choice == '3':
            user_wins, computer_wins, draws = game.get_scores()
            print(f"Current score - User: {user_wins}, Computer: {computer_wins}, Draws: {draws}")
        elif choice == '4':
            break
        else:
            print("Invalid choice. Please choose a valid option.")

if __name__ == "__main__":
    main()