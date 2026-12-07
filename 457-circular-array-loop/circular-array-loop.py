class Solution:
    def circularArrayLoop(self, nums: list[int]) -> bool:
        n = len(nums)

        def nextIndex(i):
            return (i + nums[i]) % n

        for i in range(n):
            if nums[i] == 0:
                continue

            slow = fast = i
            direction = nums[i] > 0

            while True:
                slow = nextIndex(slow)
                fast = nextIndex(fast)

                if nums[fast] == 0 or (nums[fast] > 0) != direction:
                    break

                fast = nextIndex(fast)

                if nums[slow] == 0 or nums[fast] == 0:
                    break

                if (nums[slow] > 0) != direction or \
                   (nums[fast] > 0) != direction:
                    break

                if slow == fast:
                    if slow == nextIndex(slow):
                        break
                    return True

            # Mark unsuccessful paths as visited
            curr = i

            while nums[curr] != 0 and (nums[curr] > 0) == direction:
                nxt = nextIndex(curr)
                nums[curr] = 0
                curr = nxt

        return False