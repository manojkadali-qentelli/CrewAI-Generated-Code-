import unittest
from accounts import Account, get_share_price
from unittest.mock import patch

class TestAccount(unittest.TestCase):

    def test_get_share_price(self):
        self.assertAlmostEqual(get_share_price('AAPL'), 150.0)
        self.assertAlmostEqual(get_share_price('TSLA'), 200.0)
        self.assertAlmostEqual(get_share_price('GOOGL'), 2500.0)
        self.assertAlmostEqual(get_share_price('UNKNOWN'), 0.0)

    def test_account_initialization(self):
        account = Account(1000.0)
        self.assertEqual(account.initial_deposit, 1000.0)
        self.assertEqual(account.balance, 1000.0)
        self.assertEqual(account.holdings, {})
        self.assertEqual(account.transactions, [])

    def test_deposit(self):
        account = Account(1000.0)
        account.deposit(500.0)
        self.assertEqual(account.balance, 1500.0)
        self.assertEqual(account.transactions, ['Deposit: $500.0'])

    def test_withdraw(self):
        account = Account(1000.0)
        account.withdraw(500.0)
        self.assertEqual(account.balance, 500.0)
        self.assertEqual(account.transactions, ['Withdrawal: $500.0'])

    def test_withdraw_insufficient_funds(self):
        account = Account(1000.0)
        with self.assertRaises(ValueError):
            account.withdraw(1500.0)

    def test_buy(self):
        account = Account(1000.0)
        account.buy('AAPL', 5)
        self.assertEqual(account.balance, 1000.0 - 5 * get_share_price('AAPL'))
        self.assertEqual(account.holdings, {'AAPL': 5})
        self.assertEqual(account.transactions, [f'Buy: 5 shares of AAPL at ${get_share_price("AAPL")}'])

    def test_buy_insufficient_funds(self):
        account = Account(1000.0)
        with self.assertRaises(ValueError):
            account.buy('GOOGL', 1)

    def test_sell(self):
        account = Account(1000.0)
        account.buy('AAPL', 10)
        account.sell('AAPL', 5)
        self.assertEqual(account.balance, 1000.0 - 10 * get_share_price('AAPL') + 5 * get_share_price('AAPL'))
        self.assertEqual(account.holdings, {'AAPL': 5})
        self.assertEqual(len(account.transactions), 3)

    def test_sell_insufficient_quantity(self):
        account = Account(1000.0)
        account.buy('AAPL', 5)
        with self.assertRaises(ValueError):
            account.sell('AAPL', 10)

    def test_get_balance(self):
        account = Account(1000.0)
        self.assertEqual(account.get_balance(), 1000.0)

    def test_get_holdings(self):
        account = Account(1000.0)
        account.buy('AAPL', 10)
        self.assertEqual(account.get_holdings(), {'AAPL': 10})

    def test_get_transactions(self):
        account = Account(1000.0)
        account.deposit(500.0)
        account.buy('AAPL', 10)
        self.assertEqual(len(account.get_transactions()), 2)

    def test_calculate_portfolio_value(self):
        account = Account(1000.0)
        account.buy('AAPL', 10)
        self.assertAlmostEqual(account.calculate_portfolio_value(), account.balance + 10 * get_share_price('AAPL'))

    def test_calculate_profit_loss(self):
        account = Account(1000.0)
        account.buy('AAPL', 10)
        self.assertAlmostEqual(account.calculate_profit_loss(), account.calculate_portfolio_value() - 1000.0)

if __name__ == '__main__':
    unittest.main()