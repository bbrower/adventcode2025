import unittest
from main import process_instructions

class TestDial(unittest.TestCase):
    def test_single_step_cases(self):
        test_cases = [
            (50, 'R', 49, 99, 0),      # No wrap, no land
            (50, 'R', 50, 0, 1),       # 0 wrap (strictly passing), 1 land (at 0) -> Total 1
            (50, 'L', 50, 0, 1),       # 0 wrap, 1 land (at 0) -> Total 1
            (50, 'L', 51, 99, 1),      # 1 wrap (0->99), no land -> Total 1
            (0, 'L', 100, 0, 1),       # 1 wrap (0->99 ignored), 1 land (at 0) -> Total 1
            (0, 'R', 100, 0, 1),       # 0 wrap (strictly passing), 1 land -> Total 1
            (0, 'R', 200, 0, 2),       # 1 wrap (at 100), 1 land (at 200) -> Total 2
            (0, 'L', 200, 0, 2),       # 2 wraps (0->99 ignored, -100->-101 count), 1 land -> Total 2
            (1, 'L', 1, 0, 1),         # 1->0. Land 1. Cross 0. Total 1.
            (0, 'L', 1, 99, 0),        # 0->99. Land 0. Cross 0 (0->99 ignored). Correct.
            (99, 'R', 1, 0, 1),        # 99->0. Land 1. Cross 0 (fixed). Total 1.
            (0, 'R', 1, 1, 0),         # 0->1. Land 0. Cross 0. Total 0.
            (50, 'L', 150, 0, 2),      # 50->0(pass)->99(cross)->0(land). Cross 1. Land 1. Total 2.
            (50, 'R', 150, 0, 2),      # 50->99->0(cross/pass)->0(land). Cross 1. Land 1. Total 2.
        ]
        
        for start_pos, direction, amount, expected_pos, expected_crossings in test_cases:
            line = f"{direction}{amount}"
            with self.subTest(line=line, start_pos=start_pos):
                pos, crossings, _, _ = process_instructions([line], start_position=start_pos)
                self.assertEqual(pos, expected_pos, f"Position mismatch for {line} from {start_pos}")
                self.assertEqual(crossings, expected_crossings, f"Crossings mismatch for {line} from {start_pos}")

    def test_multi_step_cases(self):
        multi_step_cases = [
            (50, ['L50', 'R50'], 1),
            (50, ['L50', 'L50'], 1),
            (50, ['R50', 'L50'], 1),
            (50, ['R50', 'R50'], 1),
        ]
        
        for start_pos, lines, expected_crossings in multi_step_cases:
            with self.subTest(lines=lines, start_pos=start_pos):
                _, crossings, _, _ = process_instructions(lines, start_position=start_pos)
                self.assertEqual(crossings, expected_crossings, f"Crossings mismatch for {lines} from {start_pos}")

if __name__ == '__main__':
    unittest.main()
