import Somma
import unittest


class TestSomma(unittest.TestCase):
    def test_add(self):
        self.assertEqual(Somma.somma(2,3),5)
        

if __name__ == "__main__":
    unittest.main()
    
