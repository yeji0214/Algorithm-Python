import math

class Solution:
    def arraySign(self, nums: list[int]) -> int:
        res = math.prod(nums)

        if res > 0:
            return 1
        elif res == 0:
            return 0
        else:
            return -1