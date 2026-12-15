class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        n = len(gain) + 1
        prefix = [0] * n 
        for i in range(1,n):
            prefix[i] = prefix[i-1] + gain[i-1]
        return max(prefix)