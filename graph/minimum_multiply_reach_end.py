#GFG
# TC = O(mod*n), n = len(arr)
# SC = O(mod)

from collections import deque
import sys
class Solution:
    def minSteps(self, arr, start, end):
        distance = [sys.maxsize for _ in range(1000)]
        
        queue = deque()
        
        queue.append([0,start])
        distance[start] = 0
        
        while queue:
            step, num = queue.popleft()
            
            if num == end:
                return step
            
            for i in arr:
                new_num = (num*i) % 1000
                new_step = step + 1
                if new_step < distance[new_num]:
                    distance[new_num] = new_step
                    queue.append([new_step, new_num])
                
        return -1
    