#gfg
#TC - O(n**3)
# SC - O(1)

class Solution:
    def floydWarshall(self, dist):
        n = len(dist)
        INF = 10**8

        for via in range(n):
            for i in range(n):
                for j in range(n):
                    if dist[i][via] != INF and dist[via][j] != INF:
                        dist[i][j] = min(dist[i][j],
                                         dist[i][via] + dist[via][j])
        return dist