import unittest
import io
import sys
from contextlib import redirect_stdout
from main import solve

class TestTachyonBeam(unittest.TestCase):
    def test_simple_split(self):
        # Create a temporary input file
        content = ".S.\n.^.\n..."
        with open('temp_test_simple.txt', 'w') as f:
            f.write(content)
        
        # Capture stdout
        f = io.StringIO()
        with redirect_stdout(f):
            solve('temp_test_simple.txt')
        output = f.getvalue().strip().split('\n')
        
        # Expected behavior:
        # Round 1: Beam moves from (0,1) S to (1,1) ^.
        # Round 2: Beam hits ^. Splits to (1,0) and (1,2).
        #          (1,0) becomes |. (1,2) becomes |.
        # Round 3: Beams move from (1,0) to (2,0) and (1,2) to (2,2).
        #          (2,0) becomes |. (2,2) becomes |.
                   
        # Let's verify row 0.
        # Row 0: `.S.` Unchanged.

        
        self.assertEqual(output[0], ".S.")
        self.assertEqual(output[1], "|^|")
        # Row 2 should have beams at sides
        self.assertEqual(output[2], "|.|")
        # Check split count
        self.assertIn("Splits: 1", output[-2])
        self.assertIn("Unique Paths: 2", output[-1])

    def test_example_file(self):
        # Just run the provided test_input.txt (which we created) and ensure no crash / basic structure.
        f = io.StringIO()
        with redirect_stdout(f):
            solve('test_input.txt')
        output = f.getvalue().strip().split('\n')
        
        self.assertTrue(len(output) > 0)
        # Check for split pattern
        # Row 2 should be ......|^|......
        self.assertEqual(output[2], "......|^|......")
        # Check for beam trails
        self.assertIn('|', output[1])
        # Check split count for example
        self.assertIn("Splits: 21", output[-2])
        # Check unique paths for example
        self.assertIn("Unique Paths: 40", output[-1])

if __name__ == '__main__':
    unittest.main()
