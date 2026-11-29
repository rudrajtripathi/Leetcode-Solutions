class Solution:
    def maximumPopulation(self, logs: list[list[int]]) -> int:
        population = [0] * 101

        for birth, death in logs:
            population[birth - 1950] += 1
            population[death - 1950] -= 1

        max_pop = 0
        current_pop = 0
        ans = 1950

        for i in range(101):
            current_pop += population[i]

            if current_pop > max_pop:
                max_pop = current_pop
                ans = 1950 + i

        return ans