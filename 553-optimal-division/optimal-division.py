class Solution:
    def optimalDivision(self, nums: List[int]) -> str:
        parts = list(map(str, nums))

        if len(parts) <= 2:
            return "/".join(parts)

        return parts[0] + "/(" + "/".join(parts[1:]) + ")"