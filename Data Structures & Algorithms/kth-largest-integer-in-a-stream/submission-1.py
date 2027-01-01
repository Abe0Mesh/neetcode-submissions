import heapq
class KthLargest:
    '''
    inv: We have a minheap of size K, at all times the top of heap is the kth largest int

    bf
    sort arr each time
    then walk backwards from end by k

    op
    [largest number , k] < to get k eahc time we can use a min heap
    [3, [1, 2, 3, 3]]

    [3]

    '''

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.n = nums
        heapq.heapify(self.n)
        while len(self.n) > k:
            heapq.heappop(self.n)

    def add(self, val: int) -> int:
        heapq.heappush(self.n, val) # 2, 3, 3] -> [2,3,3,3] -> [3,3,3]
        if len(self.n) > self.k:
            heapq.heappop(self.n)
        return self.n[0]
        
