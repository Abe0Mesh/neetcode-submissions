import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        '''
        bf
        - sort
        - index using k
        O(nlogn)/ O(n)
        op
        - min heap size k
        - pop everything in him until size == k
        - now head of heap is gartnetted to be kth biggest

        '''

        self.mh = nums
        heapq.heapify(self.mh) # [1,2,3...]

        while len(self.mh) > k:
            heapq.heappop(self.mh)

        return self.mh[0]