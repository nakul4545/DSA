class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        ans = []

        def backtrack(start, remaining, path):
            if remaining == 0:
                ans.append(path.copy())
                return

            for i in range(start, len(candidates)):

                # Skip duplicates at the same recursion level
                if i > start and candidates[i] == candidates[i - 1]:
                    continue

                # Pruning
                if candidates[i] > remaining:
                    break

                path.append(candidates[i])

                backtrack(i + 1, remaining - candidates[i], path)

                path.pop()

        backtrack(0, target, [])
        return ans