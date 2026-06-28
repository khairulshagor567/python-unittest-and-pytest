import unittest
from calculator import sum,subtract

class TestCalculator(unittest.TestCase):
    
    def test_sum(self):
        self.assertEqual(sum(2,3),5)

    def test_subtract(self):
        self.assertEqual(subtract(3,1),2)   


if __name__ == "__main__":
    unittest.main()
