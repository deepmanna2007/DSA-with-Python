# using Floyd Warshall
# leetcode - 1334
# Tc = O(n^3)
# Sc = O(n^2)

import sys
class Solution:
    def findTheCity(self, n: int, edges: list[list[int]], distanceThreshold: int) -> int:
        INF = sys.maxsize
        dist = [[INF] * n for _ in range(n)]

        for i in range(n):
            dist[i][i] = 0

        for u,v,w in edges:
            dist[u][v] = w
            dist[v][u] = w
        
        for via in range(n):
            for i in range(n):
                for j in range(n):
                    if dist[i][via] != INF and dist[via][j] != INF:
                        dist[i][j] = min(dist[i][j], dist[i][via] + dist[via][j])

        min_neighnour,city = n+1,-1
       

        for i in range(n):
            count = 0
            for j in range(n):
                count = sum(dist[i][j] <= distanceThreshold for j in range(n))

            if count <= min_neighnour:
                min_neighnour,city = count, i
        

        return city


 



        