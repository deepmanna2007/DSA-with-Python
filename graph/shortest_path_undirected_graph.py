# gfg - Shortest Path in Unweighted Graph

from collections import deque
class Solution:
    def shortestPath(self, adj: list[list[int]], src: int, dest: int) -> int:
        # code here
        v = len(adj)
        
        dist = [-1] * v
        queue = deque()
        
        dist[src] = 0
        queue.append(src, 0)
        
        while queue:
            curr_node = queue.popleft()
        
            if curr_node == dest:
                return dist[curr_node]
        
            for adjnode in adj[curr_node]:
        
                if dist[adjnode] == -1:
                    dist[adjnode] = dist[curr_node] + 1
                    queue.append(adjnode)
        
        return -1