class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])
        q = deque()
        visited = set()
        directions = [[0, -1], [0, 1], [-1, 0], [1, 0]]
        dist = 1

        def addCell(r, c):
            if (r < 0 or c < 0 or r >= ROWS or c >= COLS or (r, c) in visited or grid[r][c] == -1):
                return
            grid[r][c] = dist
            q.append([r, c])
            visited.add((r, c))

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0: # add treasures to queue first
                    q.append([r, c])
                    visited.add((r, c))

        while q: # assign distances outwards from treasures
            for i in range(len(q)):
                r, c = q.popleft()
                for dr, dc in directions:
                    addCell(r + dr, c + dc)
            dist += 1
            