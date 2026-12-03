class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        count = {}

        for n in nums:
            count[n] = count.get(n, 0) + 1

        return sum(list(k for k, v in count.items() if v == 1))