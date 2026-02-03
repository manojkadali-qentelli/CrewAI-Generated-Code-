import gradio as gr
from RockPaperScissors import RockPaperScissors

demo = gr.Blocks()

game = RockPaperScissors()

user_choice = gr.Dropdown(["Rock", "Paper", "Scissors"], label="User Choice")
computer_choice = gr.Textbox(label="Computer Choice", lines=1)
result = gr.Textbox(label="Result", lines=1)
user_wins = gr.Number(label="User Wins", value=0, precision=0)
computer_wins = gr.Number(label="Computer Wins", value=0, precision=0)
draws = gr.Number(label="Draws", value=0, precision=0)

play_round = gr.Button("Play Round")
reset_game = gr.Button("Reset Game")

def play_round_func(user_choice_value):
    computer_choice_value = game.generate_computer_choice()
    result_value = game.determine_winner(user_choice_value, computer_choice_value)
    if result_value == 'Win':
        game.user_wins += 1
    elif result_value == 'Lose':
        game.computer_wins += 1
    else:
        game.draws += 1
    return computer_choice_value, result_value, game.user_wins, game.computer_wins, game.draws

def reset_game_func():
    game.user_wins = 0
    game.computer_wins = 0
    game.draws = 0
    return "", "", game.user_wins, game.computer_wins, game.draws

play_round.click(play_round_func, inputs=user_choice, outputs=[computer_choice, result, user_wins, computer_wins, draws])
reset_game.click(reset_game_func, outputs=[computer_choice, result, user_wins, computer_wins, draws])

demo.append(gr.Column([gr.Markdown("## Rock Paper Scissors Game"), user_choice, computer_choice, result, user_wins, computer_wins, draws, gr.Row([play_round, reset_game])]))

demo.launch(server_port=7861, server_name="127.0.0.1", share=False)