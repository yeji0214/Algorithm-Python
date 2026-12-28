class Solution:
    def minTimeToType(self, word: str) -> int:
        current = 'a'
        time = 0

        for w in word:
            t = min(abs(ord(current) - ord(w)), abs(ord(current) + 26 - ord(w)), abs(ord(current) - 26 - ord(w)))
            time += (t + 1)
            current = w

        return time