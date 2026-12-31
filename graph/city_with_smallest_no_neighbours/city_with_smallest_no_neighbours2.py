# Dijkstra from every city
# leetcode - 1334
# Tc = O(n · E log n)
# Sc = O(n + E)


import sys, heapq
from typing import List

class Solution:
    def findTheCity(self, n: int, edges: List[List[int]], distanceThreshold: int) -> int:
        
        adj = [[] for _ in range(n)]
        for u, v, w in edges:
            adj[u].append((v, w))
            adj[v].append((u, w))

        INF = sys.maxsize
        def dijkstra(src: int) -> List[int]:
            dist = [INF] * n
            dist[src] = 0
            pq = [(0, src)]
            while pq:
                d, u = heapq.heappop(pq)
                if d > dist[u]:
                    continue
                for v, w in adj[u]:
                    nd = d + w
                    if nd < dist[v]:
                        dist[v] = nd
                        heapq.heappush(pq, (nd, v))
            return dist

        min_cnt, city = n + 1, -1
        for i in range(n):
            row = dijkstra(i)
            cnt = sum(d <= distanceThreshold for d in row)
            if cnt <= min_cnt:           
                min_cnt, city = cnt, i
        return city