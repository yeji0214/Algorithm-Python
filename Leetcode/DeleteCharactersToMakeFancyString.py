class Solution:
    def makeFancyString(self, s: str) -> str:
        ans = ''
        consecutive = 0

        prev = ''
        for S in s:
            if S != prev:
                consecutive = 1
            else:
                consecutive += 1
            if consecutive < 3:
                ans += S
            prev = S

        return ans