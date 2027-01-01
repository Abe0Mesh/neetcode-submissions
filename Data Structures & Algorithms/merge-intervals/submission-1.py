class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        '''
        bf
        - n^2 for each interval find all of its overlaps and merge 

        prev_end < next_start : qualifes non overlap
        if non overlap add to merged, else 

        we can have a chain of overlapping intervals, 
        so when we find a overlapping interval if we were to merge it

        either I contously update a indiviudal interval and keep merging it
        or I filter all merged intervals then loop through that
        I can contously update if I use a prev_end but for merged 

        can I use prev_end for both
        if I only up during overlap finds
        [1,2], [4,5], [2,6]
        [1,2], [2,6], [4,5]

        [1,4] , [2,3]
        merged [ [1,4]  ]
        prev = 4
        start = 2
        if 4 >=2 
        then
            pop 1 4
            [1,]
        '''

        sorted_inv = sorted(intervals, key=lambda x: x[0])

        merged = []
        merged.append(sorted_inv[0])
        for i in range(1, len(intervals)):
            prev_end = merged[-1][1]
            cur_start = sorted_inv[i][0]
            if prev_end >= cur_start: # prev_end >= next_start 
                if prev_end < sorted_inv[i][1]:
                    start, end = merged.pop()
                    merged.append([start, sorted_inv[i][1]])
            else:
                merged.append(sorted_inv[i])

        return merged

