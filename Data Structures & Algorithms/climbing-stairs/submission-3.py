class Solution:
    def climbStairs(self, n: int) -> int:
        fib = []
        for i in range(n + 1):
            if i <= 3:
                fib.append(i)
            else:
                fib.append(fib[i - 1] + fib[i - 2])
        return fib[-1]