import unittest

from test_sum import sum


class TestSum(unittest.TestCase):
    def test_list_int(self):
        """
        Test that it can sum a list of integers
        """
        data = [1, 2, 3]
        result = sum(data)
        self.assertEqual(result, 6)

if __name__ == "__main__":
    unittest.main()

#The test confirmed whether or not the method functions correctly. 
#Returned OK and the test ran in 0 seconds.
