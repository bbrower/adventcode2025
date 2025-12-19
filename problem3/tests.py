import unittest
from main import solve_line

class TestProblem3(unittest.TestCase):
    def test_solve_line(self):
        # Less than 12 digits
        self.assertEqual(solve_line("12345678901"), None)
        
        # Exactly 12 digits
        self.assertEqual(solve_line("123456789012"), 123456789012)
        
        # More than 12 digits, simple case
        # "9" at start allows taking it, then we need 11 more.
        # 98765432101231 -> 987654321231 (Greedy finds larger number than 987654321123)
        self.assertEqual(solve_line("98765432101231"), 987654321231)
        
        # Case where we skip initial small digits
        # 12398765432101211 -> 987654321211 (Greedy finds larger number than 987654321012)
        self.assertEqual(solve_line("12398765432101211"), 987654321211)

        # Example from user request (modified for 12 digits if applicable or just testing logic)
        # 987654321111111 (15 digits) -> 987654321111
        self.assertEqual(solve_line("987654321111111"), 987654321111)
        
        # Additional user requested tests
        self.assertEqual(solve_line("811111111111119"), 811111111119)
        self.assertEqual(solve_line("234234234234278"), 434234234278)
        self.assertEqual(solve_line("818181911112111"), 888911112111)

if __name__ == '__main__':
    unittest.main()
