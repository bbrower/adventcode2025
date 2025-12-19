import unittest
import main

class TestProblem6(unittest.TestCase):
    def test_input_file_results(self):
        # Parse the input file - using the TEST input for verification
        problems = main.parse_input('test_input.txt')
        
        # Verify we parsed 4 problems (blocks)
        self.assertEqual(len(problems), 4)
        
        # Solve each and verify against expected values
        results = [main.solve_problem(p) for p in problems]
        
        # Expected results based on Right-to-Left parsing of columns in example:
        # Leftmost block (Index 0): 356 * 24 * 1 = 8544
        # Second block (Index 1): 8 + 248 + 369 = 625 (This is the 3rd from right in text description)
        # Third block (Index 2): 175 * 581 * 32 = 3253600 (This is the 2nd from right)
        # Rightmost block (Index 3): 4 + 431 + 623 = 1058 (Rightmost)
        
        self.assertEqual(results[0], 8544, "Problem 1 (Leftmost) should be 8544")
        self.assertEqual(results[1], 625, "Problem 2 should be 625")
        self.assertEqual(results[2], 3253600, "Problem 3 should be 3253600")
        self.assertEqual(results[3], 1058, "Problem 4 (Rightmost) should be 1058")
        
        # Verify Grand Total
        total_sum = sum(results)
        self.assertEqual(total_sum, 3263827, "Grand Total should be 3263827")

if __name__ == '__main__':
    unittest.main()
