class Solution:
    def findGCD(self, nums: list[int]) -> int:
        n1, n2 = min(nums), max(nums)
        for i in range(n1, 0, -1):
            if n1 % i == 0 and n2 % i == 0:
                return i