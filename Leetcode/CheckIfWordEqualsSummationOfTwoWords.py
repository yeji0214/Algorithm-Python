class Solution:
    def isSumEqual(self, firstWord: str, secondWord: str, targetWord: str) -> bool:
        value = {'a': '0', 'b': '1', 'c': '2', 'd': '3', 'e': '4', 'f': '5', 'g': '6', 'h': '7', 'i': '8', 'j': '9'}

        first = ''
        for n in firstWord:
            first += value[n]
        second = ''
        for n in secondWord:
            second += value[n]
        target = ''
        for n in targetWord:
            target += value[n]

        if int(first) + int(second) == int(target):
            return True
        return False