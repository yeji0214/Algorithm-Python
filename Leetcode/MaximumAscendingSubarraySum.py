class Solution:
    def maxAscendingSum(self, nums: list[int]) -> int:
        l = len(nums)
        ans = 0

        for i in range(l):
            prev = nums[i]
            res = prev
            for j in range(i + 1, l):
                if prev < nums[j]:
                    res += nums[j]
                    prev = nums[j]
                else:
                    break
            ans = max(ans, res)

        return ans