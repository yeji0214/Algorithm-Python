class Solution:
    def maximumPopulation(self, logs: list[list[int]]) -> int:
        year = {}

        for log in logs:
            for l in range(log[0], log[1]):
                year[l] = year.get(l, 0) + 1

        return sorted(year.items(), key=lambda x:(-x[1], x[0]))[0][0]