class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        left = 0 
        summ = sum(nums)
        ans = []
        for i in range(len(nums)):
            right = summ - left - nums[i]
            ans.append(abs(left-right))
            left += nums[i]
        return ans