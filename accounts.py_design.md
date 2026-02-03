# Module: accounts.py
## Overview
The `accounts.py` module will contain a class `Account` that manages the account information for a trading simulation platform. The class will have methods to deposit and withdraw funds, buy and sell shares, calculate the total value of the portfolio, and report the holdings and profit/loss.

## Class: Account
### Attributes
* `initial_deposit`: The initial amount deposited into the account.
* `balance`: The current balance in the account.
* `holdings`: A dictionary where the keys are the share symbols and the values are the quantities owned.
* `transactions`: A list of all transactions made on the account.

### Methods
#### `__init__(self, initial_deposit)`
 Initializes a new account with the given initial deposit.
* Parameters: `initial_deposit` (float)
* Returns: None

#### `deposit(self, amount)`
 Deposits the given amount into the account.
* Parameters: `amount` (float)
* Returns: None

#### `withdraw(self, amount)`
 Withdraws the given amount from the account, if possible.
* Parameters: `amount` (float)
* Returns: None
* Raises: `ValueError` if the withdrawal would leave a negative balance.

#### `buy(self, symbol, quantity)`
 Buys the given quantity of the specified share, if possible.
* Parameters: `symbol` (str), `quantity` (int)
* Returns: None
* Raises: `ValueError` if the purchase would exceed the available balance.

#### `sell(self, symbol, quantity)`
 Sells the given quantity of the specified share, if possible.
* Parameters: `symbol` (str), `quantity` (int)
* Returns: None
* Raises: `ValueError` if the sale would exceed the available quantity.

#### `get_share_price(self, symbol)`
 Returns the current price of the specified share.
* Parameters: `symbol` (str)
* Returns: float

#### `get_balance(self)`
 Returns the current balance in the account.
* Parameters: None
* Returns: float

#### `get_holdings(self)`
 Returns a dictionary of the current holdings.
* Parameters: None
* Returns: dict

#### `get_transactions(self)`
 Returns a list of all transactions made on the account.
* Parameters: None
* Returns: list

#### `calculate_portfolio_value(self)`
 Calculates the total value of the portfolio.
* Parameters: None
* Returns: float

#### `calculate_profit_loss(self)`
 Calculates the profit or loss from the initial deposit.
* Parameters: None
* Returns: float

## Function: get_share_price(symbol)
### Overview
A test implementation of a function that returns the current price of a share.

### Parameters
* `symbol` (str): The symbol of the share.

### Returns
* float: The current price of the share.

### Example
```python
def get_share_price(symbol):
    prices = {
        'AAPL': 150.0,
        'TSLA': 200.0,
        'GOOGL': 2500.0
    }
    return prices.get(symbol, 0.0)
```

## Example Usage
```python
account = Account(1000.0)
account.deposit(500.0)
account.buy('AAPL', 10)
account.sell('AAPL', 5)
print(account.get_balance())
print(account.get_holdings())
print(account.get_transactions())
print(account.calculate_portfolio_value())
print(account.calculate_profit_loss())
```