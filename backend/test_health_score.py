import unittest
from backend.ai.health_score import calculate_health_score

class DummyGoal:
    def __init__(self, current, target):
        self.current_amount = current
        self.target_amount = target

class TestHealthScore(unittest.TestCase):
    def test_no_income(self):
        res = calculate_health_score(0, 100, [])
        self.assertEqual(res["score"], 0)
        self.assertEqual(res["status"], "Critical")

    def test_high_savings_rate(self):
        res = calculate_health_score(5000, 3000, [])
        # savings rate = 2000/5000 = 0.4 (> 20%) -> +30 score
        # Base 50 + 30 = 80
        self.assertEqual(res["score"], 80)
        self.assertEqual(res["status"], "Excellent")

    def test_with_goals(self):
        goals = [DummyGoal(50, 100), DummyGoal(20, 100)] # AVG progress = 0.35 -> 0.35 * 20 = 7 points
        res = calculate_health_score(5000, 3000, goals)
        # Base 50 + 30 (savings) + 7 (goals) = 87
        self.assertEqual(res["score"], 87)

    def test_overspending(self):
        res = calculate_health_score(2000, 3000, [])
        # Base 50 - 20 = 30
        self.assertEqual(res["score"], 30)
        self.assertEqual(res["status"], "Poor")

if __name__ == '__main__':
    unittest.main()
