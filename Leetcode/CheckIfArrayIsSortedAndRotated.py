class Solution:
    def check(self, nums: list[int]) -> bool:
        sorted_nums = sorted(nums)

        for i in range(len(nums)):
            if sorted_nums == nums[i:] + nums[:i]:
                return True
        return False