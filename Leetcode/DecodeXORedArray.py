class Solution:
    def decode(self, encoded: list[int], first: int) -> list[int]:
        arr = [first]
        current = first

        for e in encoded:
            X = e ^ current
            arr.append(X)
            current = X

        return arr