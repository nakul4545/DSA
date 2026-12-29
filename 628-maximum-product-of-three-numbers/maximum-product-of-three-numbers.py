import heapq
class Solution:
    def maximumProduct(self, nums: list[int]) -> int:
        largest = heapq.nlargest(3, nums)
        smallest = heapq.nsmallest(2, nums)
        # Take 2 smallest negative numbers and one largest in case of negative
        return max(
            largest[0] * largest[1] * largest[2],
            smallest[0] * smallest[1] * largest[0]
        )
