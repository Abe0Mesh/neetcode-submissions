class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        dist = []
        for (x,y) in points:
            d = ((x**2) + (y**2))
            dist.append([d, (x,y)])

        heapq.heapify(dist) 

        min_d = []
        for i in range(0, k):
            min_d.append(heapq.heappop(dist)[1])

        return min_d