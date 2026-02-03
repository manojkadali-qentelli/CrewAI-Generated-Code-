I now can give a great answer

import gradio as gr
from accounts import Account, get_share_price

account = Account(1000.0)

def create_account(initial_deposit):
    global account
    account = Account(initial_deposit)
    return f'Account created with initial deposit of ${initial_deposit}'

def deposit(amount):
    try:
        account.deposit(amount)
        return f'Deposit of ${amount} successful'
    except Exception as e:
        return str(e)

def withdraw(amount):
    try:
        account.withdraw(amount)
        return f'Withdrawal of ${amount} successful'
    except Exception as e:
        return str(e)

def buy(symbol, quantity):
    try:
        account.buy(symbol, quantity)
        return f'Purchase of {quantity} shares of {symbol} successful'
    except Exception as e:
        return str(e)

def sell(symbol, quantity):
    try:
        account.sell(symbol, quantity)
        return f'Sale of {quantity} shares of {symbol} successful'
    except Exception as e:
        return str(e)

def get_balance():
    return f'Current balance: ${account.get_balance()}'

def get_holdings():
    return f'Current holdings: {account.get_holdings()}'

def get_transactions():
    return f'Transactions: {account.get_transactions()}'

def calculate_portfolio_value():
    return f'Total portfolio value: ${account.calculate_portfolio_value()}'

def calculate_profit_loss():
    return f'Profit/Loss: ${account.calculate_profit_loss()}'

demo = gr.Blocks()

with demo:
    gr.Markdown("## Account Management System")
    gr.Row(
        gr.Number(label='Initial Deposit', value=1000.0),
        gr.Button('Create Account').click(create_account, inputs=None, outputs='create_account_output')
    )
    gr.Row(
        gr.Number(label='Deposit Amount', value=0.0),
        gr.Button('Deposit').click(deposit, inputs='deposit_amount', outputs='deposit_output')
    )
    gr.Row(
        gr.Number(label='Withdrawal Amount', value=0.0),
        gr.Button('Withdraw').click(withdraw, inputs='withdrawal_amount', outputs='withdrawal_output')
    )
    gr.Row(
        gr.Dropdown(['AAPL', 'TSLA', 'GOOGL'], label='Symbol'),
        gr.Number(label='Quantity', value=0),
        gr.Button('Buy').click(buy, inputs=['symbol', 'quantity'], outputs='buy_output')
    )
    gr.Row(
        gr.Dropdown(['AAPL', 'TSLA', 'GOOGL'], label='Symbol'),
        gr.Number(label='Quantity', value=0),
        gr.Button('Sell').click(sell, inputs=['symbol', 'quantity'], outputs='sell_output')
    )
    gr.Row(
        gr.Button('Get Balance').click(get_balance, inputs=None, outputs='balance_output'),
        gr.Button('Get Holdings').click(get_holdings, inputs=None, outputs='holdings_output'),
        gr.Button('Get Transactions').click(get_transactions, inputs=None, outputs='transactions_output')
    )
    gr.Row(
        gr.Button('Calculate Portfolio Value').click(calculate_portfolio_value, inputs=None, outputs='portfolio_value_output'),
        gr.Button('Calculate Profit/Loss').click(calculate_profit_loss, inputs=None, outputs='profit_loss_output')
    )
    gr.Row(
        gr.Textbox(label='Create Account Output', source='create_account_output'),
        gr.Textbox(label='Deposit Output', source='deposit_output'),
        gr.Textbox(label='Withdrawal Output', source='withdrawal_output')
    )
    gr.Row(
        gr.Textbox(label='Buy Output', source='buy_output'),
        gr.Textbox(label='Sell Output', source='sell_output')
    )
    gr.Row(
        gr.Textbox(label='Balance', source='balance_output'),
        gr.Textbox(label='Holdings', source='holdings_output'),
        gr.Textbox(label='Transactions', source='transactions_output')
    )
    gr.Row(
        gr.Textbox(label='Portfolio Value', source='portfolio_value_output'),
        gr.Textbox(label='Profit/Loss', source='profit_loss_output')
    )

demo.launch(server_port=7861, server_name="127.0.0.1", share=False)