class Solution:
    def checkZeroOnes(self, s: str) -> bool:
        ans1, ans2 = 0, 0
        one, zero = 0, 0

        if '1' not in s:
            return False
        if '0' not in s:
            return True

        if s[0] == '1':
            prev = '1'
            ans1 = 1
            one = 1
        else:
            prev = '0'
            ans2 = 1
            zero = 1

        for i in range(1, len(s)):
            if s[i] == '1':
                zero = 0
                if prev == '1':
                    one += 1
                else:
                    one = 1
            else:
                one = 0
                if prev == '0':
                    zero += 1
                else:
                    zero = 1
            prev = s[i]
            ans1, ans2 = max(ans1, one), max(ans2, zero)

        if ans1 > ans2:
            return True
        return False