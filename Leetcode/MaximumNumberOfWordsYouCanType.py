class Solution:
    def canBeTypedWords(self, text: str, brokenLetters: str) -> int:
        words = text.split()
        ans = 0

        for word in words:
            broke = False
            for w in word:
                if w in brokenLetters:
                    broke = True
                    break
            if not broke:
                ans += 1
        return ans