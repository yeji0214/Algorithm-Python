class Solution:
    def countBalls(self, lowLimit: int, highLimit: int) -> int:
        dict_count = {}

        for i in range(lowLimit, highLimit + 1):
            i = list(map(int, list(str(i))))
            
            dict_count[sum(i)] = dict_count.get(sum(i), 0) + 1

        return max(dict_count.values())