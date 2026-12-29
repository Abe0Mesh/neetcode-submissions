import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        self.mp = []
        for n in stones:
            self.mp.append(n*-1)
        heapq.heapify(self.mp)

        while len(self.mp) > 1:
            y = heapq.heappop(self.mp) * -1
            x = heapq.heappop(self.mp) * -1

            if x < y:
                heapq.heappush(self.mp, (y - x) * -1)

        if self.mp:
            return self.mp[0] * -1
        return 0