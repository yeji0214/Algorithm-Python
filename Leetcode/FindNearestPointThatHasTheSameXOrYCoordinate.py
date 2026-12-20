class Solution:
    def nearestValidPoint(self, x: int, y: int, points: list[list[int]]) -> int:
        res = []

        for i in range(len(points)):
            a, b = points[i][0], points[i][1]
            if x == a or y == b:
                res.append([i, abs(x - a) + abs(y - b)])

        if not res:
            return -1

        ans = min([y for x, y in res])
        for r in res:
            if r[1] == ans:
                return r[0]