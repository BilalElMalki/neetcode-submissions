class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) == 1:
            return 0

        profit = 0
        L = 0
        
        for R in range(len(prices)):
            if prices[R] < prices[L]:
                L = R 
            profit = max(profit,  prices[R] - prices[L])
        return profit