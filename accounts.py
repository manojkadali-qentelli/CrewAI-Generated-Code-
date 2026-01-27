class Account:
    def __init__(self, initial_deposit):
        self.balance = initial_deposit
        self.portfolio = {}
        self.transactions = []
        self.initial_deposit = initial_deposit

    def deposit(self, amount):
        self.balance += amount
        self.transactions.append({"type": "deposit", "amount": amount})

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= amount
        self.transactions.append({"type": "withdrawal", "amount": amount})

    def buy(self, symbol, quantity):
        price = get_share_price(symbol)
        cost = price * quantity
        if cost > self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= cost
        if symbol in self.portfolio:
            self.portfolio[symbol] += quantity
        else:
            self.portfolio[symbol] = quantity
        self.transactions.append({"type": "buy", "symbol": symbol, "quantity": quantity, "price": price})

    def sell(self, symbol, quantity):
        if symbol not in self.portfolio or self.portfolio[symbol] < quantity:
            raise ValueError("Insufficient shares")
        price = get_share_price(symbol)
        revenue = price * quantity
        self.balance += revenue
        self.portfolio[symbol] -= quantity
        if self.portfolio[symbol] == 0:
            del self.portfolio[symbol]
        self.transactions.append({"type": "sell", "symbol": symbol, "quantity": quantity, "price": price})

    def get_portfolio(self):
        return self.portfolio

    def get_balance(self):
        return self.balance

    def get_profit_loss(self):
        return self.balance - self.initial_deposit

    def get_transactions(self):
        return self.transactions


def get_share_price(symbol):
    prices = {
        "AAPL": 150.0,
        "TSLA": 200.0,
        "GOOGL": 3000.0
    }
    return prices.get(symbol, 0.0)


account = Account(1000)
account.deposit(500)
account.buy("AAPL", 10)
account.sell("AAPL", 5)
print(account.get_portfolio())
print(account.get_balance())
print(account.get_profit_loss())
print(account.get_transactions())