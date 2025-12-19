import unittest
from main import count_surrounding_papers, solve

class TestPaperCounting(unittest.TestCase):
    def test_count_surrounding_papers_center(self):
        grid = [
            "...",
            ".@.",
            "..."
        ]
        # Center @ has 0 neighbors
        self.assertEqual(count_surrounding_papers(grid, 1, 1), 0)

        grid_neighbors = [
            "@@@",
            "@@@",
            "@@@"
        ]
        # Center @ has 8 neighbors
        self.assertEqual(count_surrounding_papers(grid_neighbors, 1, 1), 8)

    def test_count_surrounding_papers_corners(self):
        grid = [
            "@..",
            "...",
            "..@"
        ]
        # Top-left corner
        self.assertEqual(count_surrounding_papers(grid, 0, 0), 0)
        # Bottom-right corner
        self.assertEqual(count_surrounding_papers(grid, 2, 2), 0)

        grid_neighbors = [
            ".@.",
            "@..",
            "..."
        ]
        # Top-left corner neighbors check
        self.assertEqual(count_surrounding_papers(grid_neighbors, 0, 0), 2)

    def test_count_surrounding_papers_edges(self):
        grid = [
            "...",
            "@.@",
            "..."
        ]
        # Left edge
        self.assertEqual(count_surrounding_papers(grid, 1, 0), 0)
        # Right edge
        self.assertEqual(count_surrounding_papers(grid, 1, 2), 0)

    def test_solve_small_grid(self):
        # Create a temporary file for testing solve
        with open("test_input.txt", "w") as f:
            f.write("@.@\n.@.\n@.@")
        
        # Grid:
        # @.@
        # .@.
        # @.@
        
        # (0,0): neighbors=1 (@ at 1,1) -> <4 -> Accessible
        # (0,2): neighbors=1 (@ at 1,1) -> <4 -> Accessible
        # (1,1): neighbors=4 (@ at 0,0, 0,2, 2,0, 2,2) -> >=4 -> Not Accessible
        # (2,0): neighbors=1 (@ at 1,1) -> <4 -> Accessible
        # (2,2): neighbors=1 (@ at 1,1) -> <4 -> Accessible
        
        # Total accessible: 4
        
        result = solve("test_input.txt")
        self.assertEqual(result, 5)
        
        import os
        os.remove("test_input.txt")

    def test_iterative_removal(self):
        # Create a temporary file for testing iterative removal
        # 3x3 block of @
        # @@@
        # @@@
        # @@@
        # Should result in all 9 being removed eventually
        with open("test_iterative.txt", "w") as f:
            f.write("@@@\n@@@\n@@@")
            
        result = solve("test_iterative.txt")
        self.assertEqual(result, 9)
        
        import os
        os.remove("test_iterative.txt")

if __name__ == '__main__':
    unittest.main()
