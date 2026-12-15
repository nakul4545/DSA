class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key = lambda x: x[0])
        s1 = intervals[0][0]
        e1 = intervals[0][1]
        ans = []
        for i in range(1,len(intervals)):
            s2 = intervals[i][0]
            e2 = intervals[i][1]
            if e1 >= s2:
                e1 = max(e1, e2)
            else:
                ans.append([s1,e1])
                s1 = s2
                e1 = e2
        ans.append([s1,e1])
        return ans