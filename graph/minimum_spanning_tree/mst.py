# Minimum spanning tree using prim's algorithm
# TC - O(E * logE)
# TC - O(E + N)

import heapq
class Solution:
    def primMST(self, adj: list[list[list[int]]]) -> int:
        v = len(adj)
        sum = 0
        mst = []
        vis = [0 for _ in range(v)]
        priority_queue= [[0,0,-1]]
        
        while priority_queue:
            wt, node, parent = heapq.heappop(priority_queue)
            if vis[node] == 0:
                vis[node] = 1
                if parent != -1:
                    sum += wt
                    mst.append([parent, node])
                for adjnode, wtt in adj[node]:
                    if vis[adjnode] == 0:
                        heapq.heappush(priority_queue, [wtt, adjnode, node])
                        
        return sum