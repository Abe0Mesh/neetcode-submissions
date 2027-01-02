class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        '''
        inv: when adding nums[i] to cur_sum, if less then or requal to 0, thne current sub arr is garenteed to not increase total sum, so remove it from current sum

        bf:
            - nested loop, try all combos of sub arrs and compare to find largest one

        any sum < 0, is useless so remove it from cur sub arr (reset cur sum to 0) as 
        we dont need to actualyl track the numbers in the sum
        we greedily only choose items that keep sum above 0
        op
        - i + cur_sum <= 0, reset cur sum to 0 (reset sub arr start) to i+1 as 0..i is less then 0



        '''

        if not nums:
            return 0
        # -2, -1 
        mx_sum = nums[0]
        cur_sum = 0

        for i in range(0, len(nums)): 
            if cur_sum <= 0: 
                cur_sum = 0 # 0 
            
            
            cur_sum += nums[i] 
            mx_sum = max(mx_sum, cur_sum) # 

        return mx_sum
        
        