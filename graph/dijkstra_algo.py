# using priority queue
import heapq
class Solution:
    def dijkstra(self, adj: list[list[list[int]]], src: int) -> list[int]:
        v = len(adj)
        
        
        distance = [float("inf") for _ in range(v)]
        distance[src] = 0
        priority_queue = [[0, src]]
        
        while priority_queue:
            curr_dist, node = heapq.heappop(priority_queue)
            
            if curr_dist != distance[node]:
                continue
            
            for adjnode, weight in adj[node]:
                dist_trav = curr_dist + weight
                
                if dist_trav < distance[adjnode]:
                    distance[adjnode] = dist_trav
                    heapq.heappush(priority_queue, [dist_trav, adjnode])
                    
        return distance