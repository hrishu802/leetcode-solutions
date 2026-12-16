        # Maximum x and y for the bottom-right cell.
        self.row2 = max(self.row2, x)
        self.col2 = max(self.col2, y)

        for dir in self.dirs:
            # Neighbor cell coordinates.
            new_x, new_y = x + dir[0], y + dir[1]

            # If the neighbor is within the matrix and is a farmland cell and is not visited yet.
            if (
                self.is_within_farm(new_x, new_y, len(land), len(land[0]))
                and not visited[new_x][new_y]
                and land[new_x][new_y] == 1
            ):
                self.dfs(land, visited, new_x, new_y)

    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        visited = [[False] * len(land[0]) for _ in range(len(land))]
        visited[x][y] = True
    def dfs(self, land: List[List[int]], visited: List[List[bool]], x: int, y: int):

        return 0 <= x < n and 0 <= y < m
    def is_within_farm(self, x: int, y: int, n: int, m: int) -> bool:
    # Returns true if the coordinate is within the boundary of the matrix.

        self.row2, self.col2 = 0, 0
        # Global variables with 0 value initially.
        self.dirs = [(-1, 0), (0, -1), (0, 1), (1, 0)]
class Solution:
    def __init__(self):
        # The four directions in which traversal will be done.
