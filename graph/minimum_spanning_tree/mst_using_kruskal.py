import heapq

class Solution:
    def primMST(self, adj: list[list[list[int]]]) -> int:
        v = len(adj)

        mst_sum = 0
        vis = [0] * v

        pq = [[0, 0]]

        while pq:
            wt, node = heapq.heappop(pq)

            if vis[node]:
                continue

            vis[node] = 1
            mst_sum += wt

            for adjnode, edge_wt in adj[node]:
                if not vis[adjnode]:
                    heapq.heappush(pq, [edge_wt, adjnode])

        return mst_sum