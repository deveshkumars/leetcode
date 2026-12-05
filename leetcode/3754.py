class Solution:
    def sumAndMultiply(self, n: int) -> int:
        x = [int(x) for x in str(n) if x != "0"]
        if len(x) == 0:
            return 0
        sum_x = sum(x)
        x = int("".join([x for x in str(n) if x != "0"]))
        return x * sum_x