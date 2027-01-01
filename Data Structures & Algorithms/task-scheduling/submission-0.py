import heapq
from collections import deque 
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        '''
        inv: The highest freq item with no active cooldown will always be protized, breaking ties based on Fifo


        heap = cafeteria line
        queue = waiting outside the cafeteria until ur turn 
        '''
        # if not tasks:
        #     return 0

        count = {}
        for t in tasks:
            count[t] = count.get(t, 0) + 1
        mx_hp = []
        for v in count.values():
            mx_hp.append(-1 * v)
        heapq.heapify(mx_hp) # [-3, -1 , -1]
        dq = deque() 
        # t 0
        # rem = -3
        # cl = 4
        # rem = -2
        # dq = [ (-2, 4)]

        # t 1 
        # rem = -1
        # cl = 5
        # rem = 0
        
        # t2 
        # rem = -1 
        # cl = 6 
        # rem = 0

        # t3
        # idle

        # t4
        # push -2 to heap
        # rem = -2
        # cl = 8
        # rem = -1
        # dq = (-1, 8)

        # t5 
        # 8 <= 5
        #t6
        #t7

        #t8
        # 8 === 8
        # rem = -1
        # cl = 12
        # rem = 0

        # t9
        # mx_hp and dq emp so exit while loop
        # return t which is 9

        '''
        mx_hp = [-2, -2]
        dq = []

        t 0
        rem = -2
        cl = 3
        rem = -1
        dq = [(-1, 3)]
        
        t1
        3 <= 1 ?
        rem = -2 (mx now empty)
        cl = 4
        rem = -1
        dq = [(-1, 3), (-1, 4)]

        t2
        3 <= 2?
        idle




        '''


        t = 0
        while mx_hp or dq: 
            if dq and dq[0][1] <= t: # cooldown < time
                heapq.heappush(mx_hp, dq.popleft()[0])

            if mx_hp:
                rem = heapq.heappop(mx_hp) 
                cl = t + n + 1 
                rem += 1 

                if rem < 0: # stops us after executing all tasks for unique char
                    dq.append( (rem, cl) ) # remaining, cooldown
            t += 1 


        return t