import unittest
from accounts import Account, get_share_price

class TestAccount(unittest.TestCase):

    def test_init(self):
        account = Account(1000)
        self.assertEqual(account.balance, 1000)
        self.assertEqual(account.portfolio, {})
        self.assertEqual(account.transactions, [])
        self.assertEqual(account.initial_deposit, 1000)

    def test_deposit(self):
        account = Account(1000)
        account.deposit(500)
        self.assertEqual(account.balance, 1500)
        self.assertEqual(account.transactions, [{"type": "deposit", "amount": 500}])

    def test_withdraw(self):
        account = Account(1000)
        account.withdraw(500)
        self.assertEqual(account.balance, 500)
        self.assertEqual(account.transactions, [{"type": "withdrawal", "amount": 500}])

    def test_withdraw_insufficient_balance(self):
        account = Account(1000)
        with self.assertRaises(ValueError):
            account.withdraw(1500)

    def test_buy(self):
        account = Account(1000)
        account.buy("AAPL", 5)
        self.assertEqual(account.balance, 1000 - get_share_price("AAPL") * 5)
        self.assertEqual(account.portfolio, {"AAPL": 5})
        self.assertEqual(account.transactions, [{"type": "buy", "symbol": "AAPL", "quantity": 5, "price": get_share_price("AAPL")}])

    def test_buy_insufficient_balance(self):
        account = Account(1000)
        with self.assertRaises(ValueError):
            account.buy("GOOGL", 1)

    def test_sell(self):
        account = Account(1000)
        account.buy("AAPL", 10)
        account.sell("AAPL", 5)
        self.assertEqual(account.balance, 1000 - get_share_price("AAPL") * 10 + get_share_price("AAPL") * 5)
        self.assertEqual(account.portfolio, {"AAPL": 5})
        self.assertEqual(len(account.transactions), 2)
        self.assertEqual(account.transactions[0], {"type": "buy", "symbol": "AAPL", "quantity": 10, "price": get_share_price("AAPL")})
        self.assertEqual(account.transactions[1], {"type": "sell", "symbol": "AAPL", "quantity": 5, "price": get_share_price("AAPL")})

    def test_sell_insufficient_shares(self):
        account = Account(1000)
        account.buy("AAPL", 5)
        with self.assertRaises(ValueError):
            account.sell("AAPL", 10)

    def test_get_portfolio(self):
        account = Account(1000)
        account.buy("AAPL", 5)
        self.assertEqual(account.get_portfolio(), {"AAPL": 5})

    def test_get_balance(self):
        account = Account(1000)
        self.assertEqual(account.get_balance(), 1000)

    def test_get_profit_loss(self):
        account = Account(1000)
        account.deposit(500)
        self.assertEqual(account.get_profit_loss(), 500)

    def test_get_transactions(self):
        account = Account(1000)
        account.deposit(500)
        self.assertEqual(account.get_transactions(), [{"type": "deposit", "amount": 500}])

if __name__ == '__main__':
    unittest.main()