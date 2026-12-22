import unittest

from AStar import AStar


class AStarHeuristicTests(unittest.TestCase):
    def test_orthogonal_search_includes_both_axes(self):
        grid = [[0, 0, 0], [0, 0, 0]]
        path = AStar(grid, (0, 0), (1, 2)).astar(False)
        self.assertIsNotNone(path)
        self.assertEqual(len(path) - 1, 3)

    def test_diagonal_search_uses_admissible_chebyshev_distance(self):
        grid = [[0, 0, 0], [0, 0, 0]]
        path = AStar(grid, (0, 0), (1, 2)).astar(True)
        self.assertIsNotNone(path)
        self.assertEqual(len(path) - 1, 2)


if __name__ == "__main__":
    unittest.main()
