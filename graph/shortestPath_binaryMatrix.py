from collections import deque
import sys
from collections import deque
class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        if grid[0][0] == 1:
            return -1

        rows = len(grid)
        cols = len(grid[0])

        if grid[rows-1][cols-1] == 1:
            return -1

        distance = [[sys.maxsize for _ in range(cols)] for _ in range(rows)]
        distance[0][0] = 1


        queue = deque()
        queue.append([1,0,0])

        while queue:
            dis,r,c = queue.popleft()

            for i,j in [(0,1),(0,-1),(-1,0),(1,0),(-1,1), (1,1), (1,-1), (-1, -1)]:
                new_row, new_col = r+i, c+j

                if new_row < 0 or new_row >= rows or new_col < 0 or new_col >= cols:
                    continue

                if grid[new_row][new_col] == 1:
                    continue

                new_dist = dis+1
                
                if new_dist < distance[new_row][new_col]:
                    if new_row == rows-1 and new_col == cols-1:
                        return new_dist
                    distance[new_row][new_col] = new_dist
                    queue.append([new_dist, new_row, new_col])


        return -1 if distance[rows-1][cols-1] == sys.maxsize else distance[rows-1][cols-1]













