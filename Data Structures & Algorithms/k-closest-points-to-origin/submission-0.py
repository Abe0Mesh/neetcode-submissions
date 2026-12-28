class Solution:
    import heapq
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        dist = []
        heapq.heapify(dist) 
        
        for (x,y) in points:
            d = ((x**2) + (y**2)) ** 1/2
            heapq.heappush(dist, (d, (x,y)))
        
        min_d = []
        for i in range(0, k):
            min_d.append(heapq.heappop(dist)[1])

        return min_d