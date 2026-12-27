class Solution:
    def isThree(self, n: int) -> bool:
        ans = 1

        for i in range(2, n + 1):
            if n % i == 0:
                ans += 1
            if ans > 3:
                return False
        
        if ans == 3:
            return True
        return False