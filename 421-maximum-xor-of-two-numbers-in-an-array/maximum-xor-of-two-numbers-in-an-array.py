class Solution:
    def findMaximumXOR(self, nums: List[int]) -> int:
        res = 0
        mask = 0

        for i in range(30, -1, -1):
            mask |= (1 << i)

            prefixes = {num & mask for num in nums}

            candidate = res | (1 << i)

            for prefix in prefixes:
                if candidate ^ prefix in prefixes:
                    res = candidate
                    break

        return res