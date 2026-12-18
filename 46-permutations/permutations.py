class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        def backtrack(index, res, path, used):
            if index == len(nums):
                res.append(path.copy())
                return

            choices = nums

            for choice in choices:
                if choice in used:
                    continue

                # Choose
                path.append(choice)
                used.add(choice)

                # Explore
                backtrack(index + 1, res, path, used)

                # Undo
                path.pop()
                used.remove(choice)

        res = []
        backtrack(0, res, [], set())
        return res