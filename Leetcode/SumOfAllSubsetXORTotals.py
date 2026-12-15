from itertools import combinations
from functools import reduce
from operator import xor

class Solution:
    def subsetXORSum(self, nums: list[int]) -> int:
        ans = 0

        for i in range(1, len(nums) + 1):
            result = combinations(nums, i)
            for r in result:
                ans += reduce(xor, r)

        return ans