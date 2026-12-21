class Solution:
    def makeEqual(self, words: list[str]) -> bool:
        if len(words) == 1:
            return True
        count = {}

        for word in words:
            for w in word:
                count[w] = count.get(w, 0) + 1

        for c in count:
            if count[c] % len(words) != 0:
                return False
        return True