class Solution:
    def minOperations(self, s: str) -> int:
        # 010101... 이거나 101010... 일수밖에 없음
        s1, s2, l = '01' * 5000, '10' * 5000, len(s)
        r1, r2 = s1[:l], s2[:l]

        result1, result2 = 0, 0
        for i in range(l):
            if s[i] != r1[i]:
                result1 += 1
            if s[i] != r2[i]:
                result2 += 1

        return min(result1, result2)