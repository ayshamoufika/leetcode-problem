class Solution:
    def trapRainWater(self, heightMap: list[list[int]]) -> int:
        import heapq
        if not heightMap or not heightMap[0]:
            return 0

        m, n = len(heightMap), len(heightMap[0])
        visited = [[False] * n for _ in range(m)]
        heap = []

        for i in range(m):
            for j in [0, n - 1]:
                if not visited[i][j]:
                    heapq.heappush(heap, (heightMap[i][j], i, j))
                    visited[i][j] = True

        for j in range(n):
            for i in [0, m - 1]:
                if not visited[i][j]:
                    heapq.heappush(heap, (heightMap[i][j], i, j))
                    visited[i][j] = True

        water = 0
        directions = [(0,1), (0,-1), (1,0), (-1,0)]

        while heap:
            height, r, c = heapq.heappop(heap)

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if 0 <= nr < m and 0 <= nc < n and not visited[nr][nc]:
                    visited[nr][nc] = True

                    water += max(0, height - heightMap[nr][nc])

                    new_height = max(height, heightMap[nr][nc])
                    heapq.heappush(heap, (new_height, nr, nc))

        return water
        