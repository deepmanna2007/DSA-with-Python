# leetcode - 787
# TC = O((v+e)logv)
# SC = O(v+e)

import sys
from collections import deque
class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        adj_list = [[] for _ in range(n)]
        for u,v,cost in flights:
            adj_list[u].append([v,cost])

        min_cost = [sys.maxsize for _ in range(n)]

        queue = deque()
        queue.append([0, src, 0])

        while queue:
            stop, city, cost = queue.popleft()
            
            for nxt, price in adj_list[city]:
                new_cost = cost + price
                new_stop = stop + 1

                if new_stop == k + 1 and nxt != dst:
                    continue
                if new_cost < min_cost[nxt]:
                    min_cost[nxt] = new_cost
                    queue.append([new_stop, nxt, new_cost])

        return -1 if min_cost[dst] == sys.maxsize else min_cost[dst]