class Solution:
    def longestNiceSubstring(self, s: str) -> str:
        ans_len = 0
        answer = ''

        for i in range(len(s)):
            for j in range(1, len(s) + 1):
                current = s[i:j]

                no = False
                for c in current:
                    if c.lower() not in current or c.upper() not in current:
                        no = True
                        break

                if not no and ans_len < len(current):
                    ans_len = len(current)
                    answer = current

        return answer
