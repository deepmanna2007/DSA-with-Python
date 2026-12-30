# TC - O(n · (E log V)) → about O(n² log n) on dense graphs, O(n E log n) on sparse
# SC - O(E + n)

import heapq

class Solution:
    INF = 10**8

    def floydWarshall(self, dist):
        """Fill dist with shortest-path weights using Dijkstra per source."""

        n = len(dist)

        # 1) build adjacency list once
        adj = [[] for _ in range(n)]
        for u in range(n):
            for v, w in enumerate(dist[u]):
                if u != v and w != self.INF:      # ignore self & no-edge
                    adj[u].append((v, w))

        # 2) run Dijkstra from every vertex
        for src in range(n):
            best = [self.INF] * n
            best[src] = 0
            pq = [(0, src)]

            while pq:
                d, u = heapq.heappop(pq)
                if d != best[u]:          # stale heap entry
                    continue
                for v, w in adj[u]:
                    nd = d + w
                    if nd < best[v]:
                        best[v] = nd
                        heapq.heappush(pq, (nd, v))

            dist[src][:] = best           # update the matrix row

        return dist