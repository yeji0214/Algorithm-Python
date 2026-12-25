class Solution:
    def areOccurrencesEqual(self, s: str) -> bool:
        count = {}

        for S in s:
            count[S] = count.get(S, 0) + 1

        if len(set(count.values())) == 1:
            return True
        return False