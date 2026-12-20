class Solution:
    def dfs(self, node, stack, visited, adj_list):
        visited[node] = 1
        for adjnode, _ in adj_list[node]:
            if visited[adjnode] == 0:
                self.dfs(adjnode, stack, visited, adj_list)
        stack.append(node)
        
    def shortestPath(self, V: int, edges: list[list[int]]) -> list[int]:
        # code here
        
        adj_list = [[] for _ in range(V)]
        for u,v,w in edges:
            adj_list[u].append([v, w])
            
        
        
        stack = []
        visited = [0] * V
        for i in range(V):
            if visited[i] == 0:
                self.dfs(i, stack, visited, adj_list)
            
        distance = [float("inf")] * V
        distance[0] = 0
        
        while stack:
            node = stack.pop()
            if distance[node] == float("inf"):
                continue
            for adjnode, w in adj_list[node]:
                new_d = distance[node] + w
                if new_d < distance[adjnode]:
                    distance[adjnode] = new_d
                    
        for i in range(V):
            if distance[i] == float("inf"):
                distance[i] = -1
        return distance
            
                    
