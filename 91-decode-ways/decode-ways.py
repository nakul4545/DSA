class Solution:
    def numDecodings(self, s: str) -> int:
        prev2, prev1 = 1, 1

        for i in range(len(s)):
            curr = 0

            # Single-digit decoding
            if s[i] != "0":
                curr = prev1

            # Two-digit decoding
            if i > 0 and 10 <= int(s[i-1:i+1]) <= 26:
                curr += prev2

            prev2, prev1 = prev1, curr

        return prev1