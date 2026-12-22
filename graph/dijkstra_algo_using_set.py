# Dijkstra's Algorithm using using set
# Time Complexity = O(V^2)
# Space Complexity = O(V+E)
import sys


class Solution:
    def dijkstra(self, adj: list[list[list[int]]], src: int) -> list[int]:

        # using set
        v = len(adj)

        distance = [float("inf") for _ in range(v)]
        distance[src] = 0
        my_set = set()
        my_set.add((0, src))

        while my_set:
            curr_dist, node = min(my_set)
            my_set.discard((curr_dist, node))

            if curr_dist != distance[node]:
                continue

            for adjnode, weight in adj[node]:
                dist_trav = curr_dist + weight

                if dist_trav < distance[adjnode]:
                    if distance[adjnode] != sys.maxsize:

                        my_set.discard((distance[adjnode]))
                        distance[adjnode] = dist_trav
                    my_set.add((dist_trav, adjnode))

        return distance
