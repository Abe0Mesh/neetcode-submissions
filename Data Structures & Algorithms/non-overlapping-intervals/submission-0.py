class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        '''
        goal: drop intervals until all are not overlapping

        bf
        - n^2 search matching each interval with all its overlapping ones
        op
        - sort by end
        if  (prev_end <= new_start) then valid, else
        '''

        if not intervals:
            return 0
        
        sorted_inv = sorted(intervals, key=lambda x: x[1])

        prev_end = sorted_inv[0][1]
        overlap_count = 0
        for i in range(1, len(intervals)):
            if prev_end > sorted_inv[i][0]:
                overlap_count += 1
                continue
            prev_end = sorted_inv[i][1]
            


        return overlap_count
        
