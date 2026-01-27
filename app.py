import gradio as gr
from accounts import Account, get_share_price

demo = gr.Blocks()

account = Account(1000)

gr.Markdown("## Account Management System") 

initial_deposit = gr.Number(label="Initial Deposit")
create_account = gr.Button("Create Account")

def create_account_func(initial_deposit):
    global account
    account = Account(initial_deposit)
    return account.get_balance(), account.get_portfolio(), account.get_transactions()

create_account.click(
    create_account_func,
    inputs=[initial_deposit],
    outputs=[gr.Number(label="Balance"), gr.Json(label="Portfolio"), gr.Json(label="Transactions")]
)

gr.Markdown("## Deposit Funds") 

deposit_amount = gr.Number(label="Deposit Amount")
deposit_button = gr.Button("Deposit")

def deposit_func(deposit_amount):
    account.deposit(deposit_amount)
    return account.get_balance(), account.get_portfolio(), account.get_transactions()

deposit_button.click(
    deposit_func,
    inputs=[deposit_amount],
    outputs=[gr.Number(label="Balance"), gr.Json(label="Portfolio"), gr.Json(label="Transactions")]
)

gr.Markdown("## Withdraw Funds") 

withdraw_amount = gr.Number(label="Withdraw Amount")
withdraw_button = gr.Button("Withdraw")

def withdraw_func(withdraw_amount):
    try:
        account.withdraw(withdraw_amount)
        return account.get_balance(), account.get_portfolio(), account.get_transactions()
    except ValueError as e:
        return str(e), None, None

withdraw_button.click(
    withdraw_func,
    inputs=[withdraw_amount],
    outputs=[gr.Any(label="Balance/ Error Message"), gr.Any(label="Portfolio"), gr.Any(label="Transactions")]
)

gr.Markdown("## Buy Shares") 

symbol = gr.Dropdown(["AAPL", "TSLA", "GOOGL"], label="Symbol")
quantity = gr.Number(label="Quantity")
buy_button = gr.Button("Buy")

def buy_func(symbol, quantity):
    try:
        account.buy(symbol, quantity)
        return account.get_balance(), account.get_portfolio(), account.get_transactions()
    except ValueError as e:
        return str(e), None, None

buy_button.click(
    buy_func,
    inputs=[symbol, quantity],
    outputs=[gr.Any(label="Balance/ Error Message"), gr.Any(label="Portfolio"), gr.Any(label="Transactions")]
)

gr.Markdown("## Sell Shares") 

symbol_sell = gr.Dropdown(["AAPL", "TSLA", "GOOGL"], label="Symbol")
quantity_sell = gr.Number(label="Quantity")
sell_button = gr.Button("Sell")

def sell_func(symbol_sell, quantity_sell):
    try:
        account.sell(symbol_sell, quantity_sell)
        return account.get_balance(), account.get_portfolio(), account.get_transactions()
    except ValueError as e:
        return str(e), None, None

sell_button.click(
    sell_func,
    inputs=[symbol_sell, quantity_sell],
    outputs=[gr.Any(label="Balance/ Error Message"), gr.Any(label="Portfolio"), gr.Any(label="Transactions")]
)

gr.Markdown("## Get Portfolio") 

get_portfolio_button = gr.Button("Get Portfolio")

def get_portfolio_func():
    return account.get_portfolio()

get_portfolio_button.click(
    get_portfolio_func,
    inputs=[],
    outputs=[gr.Json(label="Portfolio")]
)

gr.Markdown("## Get Balance") 

get_balance_button = gr.Button("Get Balance")

def get_balance_func():
    return account.get_balance()

get_balance_button.click(
    get_balance_func,
    inputs=[],
    outputs=[gr.Number(label="Balance")]
)

gr.Markdown("## Get Profit/Loss") 

get_profit_loss_button = gr.Button("Get Profit/Loss")

def get_profit_loss_func():
    return account.get_profit_loss()

get_profit_loss_button.click(
    get_profit_loss_func,
    inputs=[],
    outputs=[gr.Number(label="Profit/Loss")]
)

gr.Markdown("## Get Transactions") 

get_transactions_button = gr.Button("Get Transactions")

def get_transactions_func():
    return account.get_transactions()

get_transactions_button.click(
    get_transactions_func,
    inputs=[],
    outputs=[gr.Json(label="Transactions")]
)

demo.append(gr.Column([initial_deposit, create_account]))
demo.append(gr.Column([deposit_amount, deposit_button]))
demo.append(gr.Column([withdraw_amount, withdraw_button]))
demo.append(gr.Column([symbol, quantity, buy_button]))
demo.append(gr.Column([symbol_sell, quantity_sell, sell_button]))
demo.append(gr.Column([get_portfolio_button]))
demo.append(gr.Column([get_balance_button]))
demo.append(gr.Column([get_profit_loss_button]))
demo.append(gr.Column([get_transactions_button]))

demo.launch(server_port=7861, server_name="127.0.0.1", share=False)