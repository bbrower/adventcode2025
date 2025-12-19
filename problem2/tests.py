import unittest
from solution import is_invalid_id, solve

class TestProblem2(unittest.TestCase):
    def test_is_invalid_id(self):
        # True cases (repeated sequences at least twice)
        self.assertTrue(is_invalid_id(55)) # 5 repeated 2 times
        self.assertTrue(is_invalid_id(11))
        self.assertTrue(is_invalid_id(22))
        self.assertTrue(is_invalid_id(1188511885))
        
        self.assertTrue(is_invalid_id(6464))
        self.assertTrue(is_invalid_id(123123))
        
        # New rules cases
        self.assertTrue(is_invalid_id(123123123)) # 123 repeated 3 times
        self.assertTrue(is_invalid_id(1212121212)) # 12 repeated 5 times
        self.assertTrue(is_invalid_id(1111111)) # 1 repeated 7 times
        self.assertTrue(is_invalid_id(999)) # 9 repeated 3 times
        self.assertTrue(is_invalid_id(1010)) # 10 repeated 2 times (already covered but good to check)
        self.assertTrue(is_invalid_id(565656)) # 56 repeated 3 times
        self.assertTrue(is_invalid_id(824824824)) # 824 repeated 3 times
        self.assertTrue(is_invalid_id(2121212121)) # 21 repeated 5 times
        
        # False cases
        self.assertFalse(is_invalid_id(123)) # No repetition
        self.assertFalse(is_invalid_id(1234)) # No repetition
        self.assertFalse(is_invalid_id(101)) # No repetition
        self.assertFalse(is_invalid_id(12121)) # Almost, but not quite (12 repeated 2.5 times)
        self.assertFalse(is_invalid_id(10)) 
        
    def test_example_input(self):
        example_input = """
        11-22,95-115,998-1012,1188511880-1188511890,222220-222224,
        1698522-1698528,446443-446449,38593856-38593862,565653-565659,
        824824821-824824827,2121212118-2121212124
        """.replace('\n', '').strip()
        
        expected = 4174379265
        self.assertEqual(solve(example_input, verbose=False), expected)

if __name__ == '__main__':
    unittest.main()
