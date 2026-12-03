import heapq
from typing import List
class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        directions = [(0,1), (0,-1), (1,0), (-1,0)]
        min_heap = [(grid[0][0], 0, 0)]
        n = len(grid)
        visited = set()
        visited.add((0, 0))
        while min_heap:
            t, r, c = heapq.heappop(min_heap)
            if r == n-1 and c == n-1:
                return t
            for dr, dc in directions:
                nr, nc = r+dr, c+dc
                if nr > n-1 or nr < 0 or nc > n-1 or nc < 0 or (nr, nc) in visited:
                    continue
                nt = max(grid[nr][nc], t)
                visited.add((nr, nc))
                heapq.heappush(min_heap, (nt, nr, nc))
