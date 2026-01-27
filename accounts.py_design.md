# Module: accounts.py
## Overview
The `accounts.py` module contains a single class `Account` which represents a user's account in the trading simulation platform. The class encapsulates the user's balance, portfolio, and transaction history, and provides methods for depositing, withdrawing, buying, and selling shares.

## Class: Account
### Attributes
* `balance`: The user's current balance.
* `portfolio`: A dictionary where the keys are share symbols and the values are the quantities of each share.
* `transactions`: A list of transactions made by the user.
* `initial_deposit`: The user's initial deposit.

### Methods
#### `__init__(initial_deposit)`
* Initializes a new `Account` object with the given `initial_deposit`.
* Sets the `balance` to the `initial_deposit`.
* Initializes an empty `portfolio` and `transactions` list.

#### `deposit(amount)`
* Deposits the given `amount` into the user's account.
* Updates the `balance` accordingly.

#### `withdraw(amount)`
* Withdraws the given `amount` from the user's account if the user has sufficient balance.
* Updates the `balance` accordingly.
* Raises an exception if the withdrawal would result in a negative balance.

#### `buy(symbol, quantity)`
* Buys the given `quantity` of shares with the given `symbol` if the user has sufficient balance.
* Updates the `portfolio` and `balance` accordingly.
* Adds a new transaction to the `transactions` list.
* Raises an exception if the purchase would exceed the user's balance.

#### `sell(symbol, quantity)`
* Sells the given `quantity` of shares with the given `symbol` if the user has sufficient shares.
* Updates the `portfolio` and `balance` accordingly.
* Adds a new transaction to the `transactions` list.
* Raises an exception if the sale would result in a negative quantity of shares.

#### `get_portfolio()`
* Returns a dictionary representing the user's current portfolio.

#### `get_balance()`
* Returns the user's current balance.

#### `get_profit_loss()`
* Calculates and returns the profit or loss from the initial deposit.

#### `get_transactions()`
* Returns a list of all transactions made by the user.

#### `get_share_price(symbol)`
* Returns the current price of the share with the given `symbol`.
* This method is assumed to be implemented elsewhere, but a test implementation is provided for AAPL, TSLA, and GOOGL.

## Example Usage
```python
account = Account(1000)
account.deposit(500)
account.buy("AAPL", 10)
account.sell("AAPL", 5)
print(account.get_portfolio())
print(account.get_balance())
print(account.get_profit_loss())
print(account.get_transactions())
```
## Test Implementation of get_share_price
```python
def get_share_price(symbol):
    prices = {
        "AAPL": 150.0,
        "TSLA": 200.0,
        "GOOGL": 3000.0
    }
    return prices.get(symbol, 0.0)
```