import unittest
from budgetpayai.finance_tools import FinanceCalculator as F

class FinanceTests(unittest.TestCase):
    def test_savings_ceil(self):
        self.assertEqual(F.savings_goal(100, 0, 30)['months_needed'], 4)
    def test_partial_last_payment(self):
        r=F.debt_payoff(100,0,60)
        self.assertEqual((r['months_to_payoff'], r['total_paid'], r['total_interest']), (2,100,0))
    def test_zero_principal(self):
        self.assertEqual(F.compound_interest(0,0.05,1)['total_return'], '0.0%')
    def test_zero_spending(self):
        self.assertIn('error',F.analyze_spending([{'category':'food','amount':0}]))
    def test_invalid_interest(self):
        self.assertIn('error',F.debt_payoff(100,-0.1,10))
        self.assertIn('error',F.compound_interest(100,0.1,1,0))
    def test_bounded_payoff(self):
        self.assertIn('error',F.debt_payoff(1000,0,1))

if __name__ == '__main__':
    unittest.main()
