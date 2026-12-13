class Solution:
    def minOperations(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return 0

        target = nums[0] + 1
        ans = 0

        for i in range(1, len(nums)):
            n = nums[i]
            if target >= n:
                ans += target - n
                target += 1
            else:
                target = nums[i] + 1

        return ans