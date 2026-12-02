class Solution:
    def maximumTime(self, time: str) -> str:
        ans = ''

        for i in range(5):
            if time[i] == '?':
                if i == 0:
                    if time[i + 1] != '?' and time[i + 1] >= '4':
                        ans += '1'
                    else:
                        ans += '2'
                elif i == 1:
                    if ans == '2':
                        ans += '3'
                    else:
                        ans += '9'
                elif i == 3:
                    ans += '5'
                else:
                    ans += '9'
            else:
                ans += time[i]

        return ans