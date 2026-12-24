from itertools import combinations

class Solution:
    def countTriples(self, n: int) -> int:
        nums = [i for i in range(1, n + 1)]
        candi = combinations(nums, 2)
        ans = 0

        for c in candi:
            a, b = c[0], c[1]
            result = (a*a + b*b) ** 0.5
            if result <= n and result.is_integer():
                ans += 2

        return ans