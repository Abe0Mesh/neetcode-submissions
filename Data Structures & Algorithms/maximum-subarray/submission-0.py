class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        max_sum = nums[0]
        cur_sum = 0
        r = 0

        while r < len(nums):
            cur_sum += nums[r]
            if cur_sum > max_sum:
                max_sum = cur_sum
            
            if cur_sum <= 0:
                # reset
                cur_sum = 0
            
            r += 1
        return max_sum