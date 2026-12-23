#GFG question

import heapq
from collections import deque

class Solution:
    def shortestPath(self, adj: list[list[list[int]]], src: int, dest: int) -> list[int]:
        v = len(adj)
        

        dist = [float('inf')] * (v + 1)
        dist[src] = 0
        
        pq = [(0, src)]
        
        while pq:
        
            d, node = heapq.heappop(pq)
        
            if d > dist[node]:
                continue
        
            for adjnode, weight in adj[node - 1]:
        
                new_dist = d + weight
        
                if new_dist < dist[adjnode]:
                    dist[adjnode] = new_dist
                    heapq.heappush(pq, (new_dist, adjnode))
        
        if dist[dest] == float('inf'):
            return [-1]
        
        # Find lexicographically smallest path
        def dfs(node):
        
            if node == dest:
                return True
        
            for adjnode, weight in sorted(adj[node - 1]):
        
                if dist[node] + weight == dist[adjnode]:
        
                    path.append(adjnode)
        
                    if dfs(adjnode):
                        return True
        
                    path.pop()
        
            return False
        
        path = [src]
        dfs(src)
        
        return path
