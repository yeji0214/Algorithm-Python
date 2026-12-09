class Solution:
    def squareIsWhite(self, coordinates: str) -> bool:
        odd = ['a', 'c', 'e', 'g']

        if coordinates[0] in odd:
            if int(coordinates[1]) % 2 == 1:
                return False
            return True
        else:
            if int(coordinates[1]) % 2 == 0:
                return False
            return True