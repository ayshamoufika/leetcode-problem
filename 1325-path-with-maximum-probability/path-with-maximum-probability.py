import heapq

class Solution:
    def maxProbability(self, n, edges, succProb, start, end):
        graph = [[] for _ in range(n)]

        for i in range(len(edges)):
            u, v = edges[i]
            p = succProb[i]

            graph[u].append((v, p))
            graph[v].append((u, p))

        prob = [0.0] * n
        prob[start] = 1.0

        heap = [(-1.0, start)]

        while heap:
            curr_prob, node = heapq.heappop(heap)
            curr_prob = -curr_prob

            if curr_prob < prob[node]:
                continue

            if node == end:
                return curr_prob

            for neighbor, p in graph[node]:
                new_prob = curr_prob * p

                if new_prob > prob[neighbor]:
                    prob[neighbor] = new_prob
                    heapq.heappush(heap, (-new_prob, neighbor))

        return 0.0
        