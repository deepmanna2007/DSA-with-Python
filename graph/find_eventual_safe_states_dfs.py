class Solution:
    def dfs(self, curr_node, adj_list, vis, path_vis, is_safe):
        vis[curr_node] = 1
        path_vis[curr_node] = 1

        for adjnode in adj_list[curr_node]:
            if vis[adjnode] == 0:
                ans = self.dfs(adjnode, adj_list, vis, path_vis, is_safe)
                if ans == False:
                    return False
                elif path_vis[adjnode] == 1:
                    return False
        path_vis[curr_node] = 0
        is_safe[curr_node] = 1
        return True


    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
        v = len(graph)
        vis = [0 for _ in range(v)]
        path_vis = [0 for _ in range(v)]
        is_safe = [0 for _ in range(v)]
        
        for i in range(v):
            if vis[i] == 0:
                self.dfs(i, graph, vis, path_vis, is_safe)
            
        result = []
        for i in range(v):
            if is_safe[i] == 1:
                result.append(i)
        return result