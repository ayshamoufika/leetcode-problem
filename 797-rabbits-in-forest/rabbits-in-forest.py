import math

class Solution:
    def numRabbits(self, answers):
        count = {}

        for ans in answers:
            count[ans] = count.get(ans, 0) + 1

        total = 0

        for ans, freq in count.items():
            group = ans + 1
            total += math.ceil(freq / group) * group

        return total

        