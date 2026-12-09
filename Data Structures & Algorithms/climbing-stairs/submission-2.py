class Solution:
    def climbStairs(self, n: int) -> int:
        # for 0: 0
        # for 1: 1
        # for 2: 2
        # for 3: 3
        # for 4: 5 (1111, 22, 211, 121, 112)
        # for 5: 8 (11111, 221, 212, 122, 1112, 1121, 1211, 2111)
        # if n <= 3:
        #     return n
        # return self.climbStairs(n - 1) + self.climbStairs(n - 2)
        fib = []
        for i in range(n + 1):
            if i <= 3:
                fib.append(i)
            else:
                fib.append(fib[i - 1] + fib[i - 2])
        return fib[-1]