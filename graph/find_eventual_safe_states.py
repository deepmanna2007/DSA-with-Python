# leetcode 802

from collections import deque


class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
        v = len(graph)

        adj_list = [[] for _ in range(v)]
        for node in range(v):
            for adjnode in graph[node]:
                adj_list[adjnode].append(node)

        indegrees = [0] * v
        for node in range(v):
            for adjnode in adj_list[node]:
                indegrees[adjnode] += 1

        queue = deque()
        for node in range(v):
            if indegrees[node] == 0:
                queue.append(node)

        result = []

        while queue:
            node = queue.popleft()
            result.append(node)
            for adjnode in adj_list[node]:
                indegrees[adjnode] -= 1
                if indegrees[adjnode] == 0:
                    queue.append(adjnode)

        result.sort()
        return result
