class Solution:
    def countGoodRectangles(self, rectangles: List[List[int]]) -> int:
        res = []

        for r in rectangles:
            res.append(min(r))

        maxLen = max(res)

        return res.count(maxLen)