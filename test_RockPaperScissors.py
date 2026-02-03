import unittest
from unittest.mock import patch
from RockPaperScissors import RockPaperScissors
import random

class TestRockPaperScissors(unittest.TestCase):

    def test_init(self):
        game = RockPaperScissors()
        self.assertEqual(game.user_wins, 0)
        self.assertEqual(game.computer_wins, 0)
        self.assertEqual(game.draws, 0)
        self.assertEqual(game.choices, ['Rock', 'Paper', 'Scissors'])

    def test_generate_computer_choice(self):
        game = RockPaperScissors()
        choice = game.generate_computer_choice()
        self.assertIn(choice, game.choices)

    def test_determine_winner_win(self):
        game = RockPaperScissors()
        self.assertEqual(game.determine_winner('Rock', 'Scissors'), 'Win')
        self.assertEqual(game.determine_winner('Scissors', 'Paper'), 'Win')
        self.assertEqual(game.determine_winner('Paper', 'Rock'), 'Win')

    def test_determine_winner_lose(self):
        game = RockPaperScissors()
        self.assertEqual(game.determine_winner('Rock', 'Paper'), 'Lose')
        self.assertEqual(game.determine_winner('Scissors', 'Rock'), 'Lose')
        self.assertEqual(game.determine_winner('Paper', 'Scissors'), 'Lose')

    def test_determine_winner_draw(self):
        game = RockPaperScissors()
        self.assertEqual(game.determine_winner('Rock', 'Rock'), 'Draw')
        self.assertEqual(game.determine_winner('Scissors', 'Scissors'), 'Draw')
        self.assertEqual(game.determine_winner('Paper', 'Paper'), 'Draw')

    @patch('builtins.input', return_value='Rock')
    def test_play_round_valid_choice(self, mock_input):
        game = RockPaperScissors()
        with patch('random.choice', return_value='Scissors'):
            game.play_round()
            self.assertEqual(game.user_wins, 1)
            self.assertEqual(game.computer_wins, 0)
            self.assertEqual(game.draws, 0)

    @patch('builtins.input', side_effect=['Invalid', 'Rock'])
    def test_play_round_invalid_choice(self, mock_input):
        game = RockPaperScissors()
        with patch('random.choice', return_value='Scissors'):
            game.play_round()
            self.assertEqual(game.user_wins, 1)
            self.assertEqual(game.computer_wins, 0)
            self.assertEqual(game.draws, 0)

    def test_reset_game(self):
        game = RockPaperScissors()
        game.user_wins = 1
        game.computer_wins = 1
        game.draws = 1
        game.reset_game()
        self.assertEqual(game.user_wins, 0)
        self.assertEqual(game.computer_wins, 0)
        self.assertEqual(game.draws, 0)

    def test_get_scores(self):
        game = RockPaperScissors()
        game.user_wins = 1
        game.computer_wins = 1
        game.draws = 1
        user_wins, computer_wins, draws = game.get_scores()
        self.assertEqual(user_wins, 1)
        self.assertEqual(computer_wins, 1)
        self.assertEqual(draws, 1)

if __name__ == "__main__":
    unittest.main()