class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        x = ""
        for i in digits:
            x += str(i)
        summ = int(x) + 1
        summ = str(summ)
        return [int(i) for i in list(summ)]