class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # min_price = prices[0]
        max_profit = 0
        # for p in prices:
            # min_price = min(min_price, p)
            # max_profit = max(max_profit, )
        for end in range(len(prices)):
            for start in range(end):
             
                max_profit = max(max_profit, prices[end]-prices[start])
        return max_profit
                

        