import unittest
from calculator import add,sub,multiply

class TestCalculation(unittest.TestCase):
    
    def test_add(self):
        self.assertEqual(add(2,3),5)

    def test_sub(self):
        self.assertEqual(sub(3,2),1)  

    def test_multiply(self):
        self.assertEqual(multiply(3,5),15)

if __name__ == "__main__":
    unittest.main()              