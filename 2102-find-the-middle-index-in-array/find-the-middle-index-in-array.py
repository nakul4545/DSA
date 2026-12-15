class Solution:
    def findMiddleIndex(self, nums: list[int]) -> int:
        left = 0 
        summ = sum(nums)
        for i in range(len(nums)):
            
            right = summ - left - nums[i]
            if left == right:
                return i 
            left += nums[i]
        return -1
