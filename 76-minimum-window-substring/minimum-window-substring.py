from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        target = Counter(t)
        min_len = float("inf")
        window = Counter()
        low = 0 
        result = ""
        for high in range(len(s)):
            window[s[high]] += 1
            while all(window[c] >= freq for c, freq in target.items()):
                if high - low + 1< min_len:
                    min_len = high - low + 1
                    result = s[low:high + 1]
                window[s[low]] -= 1
                low += 1
        return result