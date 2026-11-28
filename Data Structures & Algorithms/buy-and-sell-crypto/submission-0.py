class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        for i, price_i in enumerate(prices):
            for j, price_j in enumerate(prices):
                if i >= j:
                    continue
                pnl = price_j - price_i
                print(price_j, price_i)
                if pnl > profit:
                    profit = pnl
        return profit