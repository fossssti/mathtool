import unittest

from calc.equation import solve

class UrTests(unittest.TestCase):
    def test_ur(self):
        self.assertEqual(solve(1, 2, -3)[2], [1, -3])
        
        # self.assertEqual(solv_r, (1,-3))
if __name__ == '__main__':
    unittest.main()        
