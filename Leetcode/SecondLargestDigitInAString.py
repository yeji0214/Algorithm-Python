class Solution:
    def secondHighest(self, s: str) -> int:
        nums = []

        for S in s:
            if '0' <= S <= '9':
                nums.append(S)

        result = sorted(set(nums), reverse=True)

        if len(result) > 1:
            return int(result[1])
        return -1