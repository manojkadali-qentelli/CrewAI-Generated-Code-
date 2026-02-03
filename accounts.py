def get_share_price(symbol):
    prices = {
        'AAPL': 150.0,
        'TSLA': 200.0,
        'GOOGL': 2500.0
    }
    return prices.get(symbol, 0.0)


class Account:
    def __init__(self, initial_deposit):
        self.initial_deposit = initial_deposit
        self.balance = initial_deposit
        self.holdings = {}
        self.transactions = []

    def deposit(self, amount):
        self.balance += amount
        self.transactions.append(f'Deposit: ${amount}')

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError('Withdrawal would leave a negative balance')
        self.balance -= amount
        self.transactions.append(f'Withdrawal: ${amount}')

    def buy(self, symbol, quantity):
        price = get_share_price(symbol)
        total_cost = price * quantity
        if total_cost > self.balance:
            raise ValueError('Purchase would exceed the available balance')
        self.balance -= total_cost
        if symbol in self.holdings:
            self.holdings[symbol] += quantity
        else:
            self.holdings[symbol] = quantity
        self.transactions.append(f'Buy: {quantity} shares of {symbol} at ${price}')

    def sell(self, symbol, quantity):
        if symbol not in self.holdings or self.holdings[symbol] < quantity:
            raise ValueError('Sale would exceed the available quantity')
        price = get_share_price(symbol)
        total_revenue = price * quantity
        self.balance += total_revenue
        self.holdings[symbol] -= quantity
        if self.holdings[symbol] == 0:
            del self.holdings[symbol]
        self.transactions.append(f'Sell: {quantity} shares of {symbol} at ${price}')

    def get_balance(self):
        return self.balance

    def get_holdings(self):
        return self.holdings

    def get_transactions(self):
        return self.transactions

    def calculate_portfolio_value(self):
        total_value = self.balance
        for symbol, quantity in self.holdings.items():
            total_value += get_share_price(symbol) * quantity
        return total_value

    def calculate_profit_loss(self):
        return self.calculate_portfolio_value() - self.initial_deposit


account = Account(1000.0)
account.deposit(500.0)
account.buy('AAPL', 10)
account.sell('AAPL', 5)
print(account.get_balance())
print(account.get_holdings())
print(account.get_transactions())
print(account.calculate_portfolio_value())
print(account.calculate_profit_loss())