import heapq

"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        '''
        if prev_end > cur_start == conflict
        bf
        - 

        invariant: We check the earlest unseen end time and check if previous end time is greater then current start time, meaning there is a coflcit, if conflict we check if theres an open room else create new room, then we update prev_end


        case1 [(0,40),(5,10),(15,20)] 
        sort by end (5,10), (15,20) (0,40), (5,50)
        rc = 1
        prev = 10,  (set before loop)

        10 > 15? no
        prev = 20

        20 > 0? yes
        then rc = 2
        prev = 40

        40 > 5? yes
        then rc = 3
        prev = 50

        return 3 


        case2 [[1, 4], [2, 3]]
        prev = 4 (set before loop)
        rc = 1

        4 > 2?
        then rc = 2, 
        prev = 3

        return 2

        failed: 
        intervals=[(1,5),(2,6),(3,7),(4,8),(5,9)]
            rc1
            prev = 5

            5 > 2? 
            then rc = 1
            this fails because (1,5) and (5,9) can share a room
            so this alg needs a way to open up a room 
            we could do this by seeing if our current meeting start time
            is greater then the earliest meeting stop time and pop
            which is kind of expensive to pop from the start of a lsit
            we could just have a pointer instead 


        '''
        if not intervals:
            return 0

        sorted_inv = sorted(intervals, key=lambda x : x.start)
        
        mx_c = 1
        ac_meet_end = []
        
        heapq.heappush(ac_meet_end, sorted_inv[0].end) 

        for i in range(1, len(intervals)):
            if ac_meet_end[0] <= sorted_inv[i].start: # earliest end > cur start, no av room
                heapq.heappop(ac_meet_end)
            heapq.heappush(ac_meet_end, sorted_inv[i].end)
            mx_c = max(mx_c, len(ac_meet_end))
        
        return mx_c


